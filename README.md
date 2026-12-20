# Laboratório de segurança de autenticação — Kali Linux e Medusa

Projeto de segurança da informação para o desafio da DIO. O objetivo é estudar vulnerabilidades de autenticação em FTP, aplicações web e SMB, compreender o comportamento de força bruta e password spraying e avaliar mecanismos de prevenção.

**Autor:** Isaque Caldeira de Oliveira Lima  
**Escopo:** ambiente próprio, laboratório isolado e dados fictícios.

> **Status do projeto:** estudo documentado e simulação offline reproduzível em Python. Os cenários com Kali Linux, Medusa, Metasploitable 2 e DVWA são roteiros de laboratório; não houve execução dessas VMs neste ambiente. Os resultados publicados são de um modelo didático local, não de serviços de rede reais.

## 1. Fundamentos

Uma tentativa de autenticação compara as credenciais fornecidas com as informações aceitas pelo sistema. Quando um serviço permite tentativas excessivas, credenciais previsíveis podem causar exposição indevida.

| Técnica | Característica | Sinal de alerta |
|---|---|---|
| Força bruta | Muitas combinações de senhas para uma conta | Falhas concentradas em uma identidade |
| Ataque de dicionário | Tentativas com uma lista limitada de candidatos | Falhas repetidas com eventual sucesso |
| Password spraying | Poucos candidatos distribuídos entre diversas contas | Várias identidades com falhas correlacionadas |
| Credential stuffing | Reutilização de credenciais previamente expostas | Tentativas incomuns em diversas contas |

A enumeração de usuários consiste em descobrir se determinadas identidades existem. Ela aumenta a exposição quando sistemas retornam mensagens diferentes para contas inválidas e senhas incorretas.

## 2. Arquitetura proposta

```mermaid
flowchart LR
    H["Host físico / VirtualBox"] --- N["Rede host-only<br/>isolada"]
    N --- K["VM 1<br/>Kali Linux<br/>Medusa"]
    N --- M["VM 2<br/>Metasploitable 2<br/>FTP / Samba / DVWA"]
```

| Componente | Finalidade |
|---|---|
| VirtualBox | Virtualização e isolamento |
| Kali Linux | Estação de auditoria |
| Medusa | Auditor de autenticação modular |
| Metasploitable 2 | VM intencionalmente vulnerável |
| DVWA | Aplicação web para estudo de vulnerabilidades |
| Python 3 | Modelo offline para comparar controles |

A rede **host-only** permite comunicação entre as VMs e o host, sem conectá-las diretamente à rede física. Não é a mesma coisa que o modo **Rede interna**, que limita a comunicação às VMs participantes. Não utilizar adaptador em bridge, redirecionamento de portas ou NAT na VM vulnerável durante os experimentos.

Veja [configuração do laboratório](docs/ambiente.md) e [cenários de auditoria](docs/cenarios.md).

## 3. Cenários estudados

### FTP

O FTP normalmente utiliza a porta TCP 21 para o canal de controle. No cenário de laboratório, o problema avaliado é a aceitação de uma senha previsível e a ausência de limitação de falhas. O resultado de autenticação deve ser validado com uma conta de teste, sem acessar ou coletar arquivos de terceiros.

**Mitigação:** substituir FTP sem criptografia por SFTP quando possível, usar contas individuais, senhas exclusivas, restrição de rede e monitoração de falhas.

### Aplicação web — DVWA

O formulário de login representa o ponto de entrada de uma aplicação web. O risco é a repetição automatizada de tentativas e a divulgação de informações pelas mensagens de erro. A avaliação deve distinguir falhas de credencial, erros de aplicação e sessões realmente autenticadas.

**Mitigação:** limitação de tentativas, autenticação multifator, respostas genéricas, armazenamento seguro de senhas e alertas sobre padrões anormais. HTTPS protege o tráfego, mas não torna uma senha fraca segura.

### SMB — password spraying

O SMB fornece compartilhamento de arquivos e recursos, geralmente pela porta TCP 445. O cenário analisa falhas distribuídas entre contas fictícias. Uma política exclusivamente por usuário pode não detectar o padrão distribuído; por isso, a correlação de eventos é importante.

**Mitigação:** restringir SMB às redes necessárias, remover protocolos legados, aplicar mínimo privilégio, eliminar senhas reutilizadas e observar tentativas envolvendo múltiplas contas.

## 4. Experimento reproduzível

O script didático não acessa a rede, não executa Medusa, não descobre usuários nem tenta autenticação contra máquinas. Ele representa os resultados em memória usando eventos sintéticos e compara as políticas de autenticação em três cenários.

Requisitos: Python 3.10 ou superior, sem dependências externas.

```bash
python3 scripts/simulacao.py
python3 -m unittest discover -s tests -v
```

No Windows, substitua `python3` por `py` ou `python`, conforme a instalação.

### Resultados da simulação offline

| Cenário | Política | Tentativas permitidas | Negadas por falha | Bloqueadas por controle | Sucessos |
|---|---|---:|---:|---:|---:|
| FTP | Sem limite | 5 | 4 | 0 | 1 |
| FTP | Limite por conta | 3 | 3 | 2 | 0 |
| Web | Sem limite | 5 | 4 | 0 | 1 |
| Web | Limite por conta + MFA | 3 | 3 | 2 | 0 |
| SMB | Limite só por conta | 4 | 3 | 0 | 1 |
| SMB | Correlação entre contas | 3 | 3 | 1 | 0 |

A simulação considera janelas de observação fixas e pequenas, parâmetros escolhidos apenas para facilitar o estudo. Não são recomendações de limites para produção.

O teste de MFA isolado também verifica que uma senha correta não garante acesso sem o segundo fator. A correlação SMB é demonstrada por um alerta quando três identidades distintas apresentam falhas, e a próxima tentativa é bloqueada nesse modelo.

Os resultados gerados pelo programa estão em [evidencias/resultado_simulacao.txt](evidencias/resultado_simulacao.txt). Os testes automatizados estão em [tests/](tests/).

## 5. Recomendações gerais

| Controle | Efeito esperado |
|---|---|
| Senhas longas, exclusivas e gerenciadas | Reduz a previsibilidade e reutilização |
| MFA, quando o serviço suportar | Adiciona uma barreira independente da senha |
| Limitação de tentativas e atrasos progressivos | Reduz tentativas excessivas |
| Mensagens genéricas de erro | Dificulta descoberta de identidades |
| Logs centralizados e alertas correlacionados | Identifica padrões entre contas e serviços |
| Segmentação e menor privilégio | Reduz a superfície e o impacto de acesso indevido |
| Atualizações e desativação de versões legadas | Reduz riscos adicionais de protocolos e serviços |

Bloqueios precisam ser calibrados: uma política muito rígida pode causar indisponibilidade para usuários legítimos. É importante separar deteções, alertas e respostas automáticas.

## 6. Estrutura do projeto

```text
.
├── README.md
├── docs/
│   ├── ambiente.md
│   ├── cenarios.md
│   └── registro_testes.md
├── wordlists/
│   ├── usuarios-exemplo.txt
│   └── senhas-ficticias.txt
├── scripts/
│   └── simulacao.py
├── tests/
│   └── test_simulacao.py
└── evidencias/
    ├── resultado_simulacao.txt
    └── testes_automatizados.txt
```

## 7. Conclusão

Este estudo demonstra que a proteção da autenticação depende de mais do que escolher uma senha complexa. Controles de rede, limitação de tentativas, fatores adicionais e análise de eventos devem funcionar em conjunto. O modelo offline esclarece por que limitar tentativas por conta ajuda contra força bruta, mas não basta, sozinho, diante de falhas distribuídas.

## Referências

- [DIO — Criando um Ataque Brute Force de senhas com Medusa e Kali Linux](https://hermes.dio.me/files/assets/2dd3d3ad-b7e5-4325-8d1d-ddd8e7205fea.pdf) — material indicado no enunciado.
- [Kali Linux — Medusa](https://www.kali.org/tools/medusa/)
- [Oracle VirtualBox — Virtual Networking](https://docs.oracle.com/en/virtualization/virtualbox/7.2/user/networkingdetails.html)
- [Rapid7 — Metasploitable 2](https://docs.rapid7.com/metasploit/metasploitable-2/)
- [DVWA — repositório oficial](https://github.com/digininja/DVWA)
- [MITRE ATT&CK — Password Spraying (T1110.003)](https://attack.mitre.org/techniques/T1110/003/)
- [OWASP — Authentication Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html)


---

## Projeto adicional: DIO Agent — Segurança Cibernética

Especialização do DIO Agent com uma skill de análise de vulnerabilidades, base de conhecimento de AppSec, persona de segurança defensiva e laboratório local de SQL Injection com correção por consultas parametrizadas.

**[Acessar a pasta do projeto](dio-agent-security-specialization/README.md)**

