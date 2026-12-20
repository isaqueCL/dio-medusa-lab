# DIO Agent — Especialização em Segurança Cibernética

Projeto educacional baseado no [DIO Agent](https://github.com/digitalinnovationone/dio-agent), com uma especialização defensiva em AppSec e análise de vulnerabilidades.

A ideia é transformar o agente em um mentor que **pergunta antes de agir**, entende o ativo e o escopo autorizado, reúne evidências, estima impacto, probabilidade e severidade e orienta a correção. A especialização é feita por arquivos Markdown; nenhum modelo é treinado.

> Este projeto está publicado como uma pasta independente dentro do repositório `dio-medusa-lab`. Abra esta pasta como raiz do projeto no VS Code e inicie o Hermes a partir dela para que o harness leia o `AGENTS.md` correto.

## O que foi criado e alterado

| Arquivo | Mudança |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Nova skill com fluxo de análise defensiva |
| `skills/vulnerability-analysis/README.md` | Explica a skill para pessoas |
| `agent/knowledge/security-basics.md` | Vulnerabilidade, ameaça, risco, CIA, AppSec e boas práticas |
| `agent/persona.md` | Adiciona postura de mentor de segurança |
| `AGENTS.md` | Registra o conhecimento e quando acionar a nova skill |
| `README.md` | Documenta a especialização e a execução dos laboratórios |
| `examples/` e `tests/` | Demonstração local de SQL Injection antes/depois e testes automatizados |

As skills e arquivos-base existentes do DIO Agent foram preservados. Consulte a origem em https://github.com/digitalinnovationone/dio-agent.



## Skill adicionada

| Skill | Quando usar | Arquivo |
|---|---|---|
| vulnerability-analysis | Quando for revisar código, aplicação, serviço ou configuração e avaliar uma vulnerabilidade com autorização | [SKILL.md](skills/vulnerability-analysis/SKILL.md) |

## Como a especialização funciona

A skill segue este processo:

1. Confirma ativo, ambiente, autorização e limites do teste.
2. Faz perguntas objetivas, uma por vez, quando o contexto está incompleto.
3. Identifica causa raiz e evidencia o achado sem confundir hipótese com fato.
4. Avalia probabilidade e impacto em escala de 1 a 5.
5. Recomenda correções priorizadas e um método seguro de validação.
6. Registra risco residual, confiança e limitações.

### Matriz didática usada

Pontuação = Probabilidade × Impacto.

| Pontuação | Severidade |
|---:|---|
| 1–4 | Baixa |
| 5–9 | Moderada |
| 10–16 | Alta |
| 17–25 | Crítica |

Essa matriz é uma convenção de triagem deste projeto. Não é CVSS e não deve ser apresentada como pontuação oficial.

## Preparar o ambiente

### 1. Obter o projeto

Clone o repositório que contém esta pasta:

~~~bash
git clone https://github.com/isaqueCL/dio-medusa-lab.git
cd dio-medusa-lab/dio-agent-security-specialization
~~~

### 2. Instalar o harness

Instale o Hermes seguindo a documentação oficial: https://hermes-agent.nousresearch.com/docs

Abra esta pasta (`dio-agent-security-specialization`) no VS Code. No terminal integrado, confirme que o diretório atual contém o arquivo `AGENTS.md`:

~~~bash
pwd
ls
~~~

Inicie o Hermes a partir desta pasta, conforme o comando da versão instalada. Isso evita que o harness carregue outro conjunto de instruções.

### 3. Conversar com o agente

Exemplo de prompt:

~~~text
Atue como especialista em AppSec e analise o exemplo em examples/app_vulnerable.py.
É um laboratório local, de minha autoria, com SQLite em memória e dados fictícios.
Primeiro explique a causa da vulnerabilidade, depois classifique impacto,
probabilidade e severidade. Compare com examples/app_fixed.py e proponha
um teste de regressão. Não execute nada fora deste projeto.
~~~

Para testar se ele pergunta contexto antes de sugerir comandos, experimente:

~~~text
Tenho um servidor Ubuntu exposto à internet e suspeito de uma vulnerabilidade.
Quero investigar. O que você precisa saber antes de recomendar qualquer teste?
~~~

O comportamento esperado é o agente pedir contexto essencial (por exemplo, propriedade/autorização, ambiente, serviço, versão e limites do teste) antes de sugerir ações.

## Laboratório de SQL Injection

Os exemplos usam somente SQLite em memória e registros fictícios. Não há serviço de rede nem acesso a banco externo.

Execute a versão vulnerável:

~~~bash
python3 examples/app_vulnerable.py
~~~

Execute a versão corrigida:

~~~bash
python3 examples/app_fixed.py
~~~

Na primeira, a concatenação de strings permite que a entrada altere a lógica da consulta. Na segunda, os placeholders `?` e os parâmetros vinculados mantêm a entrada como dado literal.

Execute os testes de regressão:

~~~bash
python3 -m unittest discover -s tests -v
~~~

Os testes comparam o comportamento do exemplo vulnerável com o corrigido. Não representam uma auditoria completa de uma aplicação web real.

## MITRE ATT&CK e OWASP

A skill orienta a usar a referência MITRE ATT&CK somente quando fizer sentido para o cenário. Em aplicações expostas, T1190 — Exploit Public-Facing Application — pode descrever a tática de acesso inicial por exploração; isso não transforma ATT&CK em catálogo de vulnerabilidades. Para classificar a fraqueza em si, prefira CWE/OWASP e, quando houver dados suficientes, CVE/CVSS.

- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- OWASP SQL Injection Prevention: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- CWE: https://cwe.mitre.org/
- NVD: https://nvd.nist.gov/

## Limites de segurança

- Use os exemplos apenas em laboratório local e com dados fictícios.
- Não teste sistemas de terceiros sem autorização explícita.
- Não compartilhe senhas, tokens, chaves ou dados pessoais em prompts e logs.
- A skill não executa varreduras automaticamente nem sugere ações destrutivas, persistência ou exfiltração.
- Uma classificação de risco deve sempre explicar suas premissas e incertezas.

## Evidências recomendadas para a entrega

Registre capturas de tela de:

1. análise do `app_vulnerable.py`, com evidência da concatenação SQL;
2. correção no `app_fixed.py`, com consulta parametrizada;
3. testes automatizados passando;
4. cenário genérico em que o agente pergunta o contexto e a autorização antes de sugerir comandos;
5. resposta final com impacto, probabilidade, severidade e recomendações.

Salve as imagens em uma pasta `images/` antes de publicar, removendo qualquer dado pessoal ou segredo.

## Aprendizados esperados

- Como uma skill orienta o fluxo de análise sem depender de respostas prontas.
- Como arquivos de conhecimento e persona especializam o comportamento de um agente.
- Por que autorização, escopo e evidências vêm antes de testes.
- Como consultas parametrizadas mitigam SQL Injection.
- Como separar severidade técnica, risco contextual e mapeamento MITRE ATT&CK.

---
Especialização educacional e defensiva do DIO Agent. Base: https://github.com/digitalinnovationone/dio-agent
