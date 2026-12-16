# Cenários de estudo

## Escopo e critérios

Utilizar somente as VMs próprias e contas descartáveis do laboratório. Não testar sistemas de terceiros, endereços públicos ou redes corporativas. Os parâmetros de tentativas neste trabalho são representados pelo modelo offline, com resultados sintéticos.

### 1. FTP — força bruta / dicionário

- Hipótese: sem proteção contra tentativas repetidas, uma credencial previsível pode ser aceita após diversas falhas.
- Preparação: estudar o módulo FTP do Medusa pela ajuda local e definir uma conta exclusiva de laboratório.
- Observação: comparar falhas consecutivas para a mesma identidade com o comportamento de um controle de limite de tentativas.
- Validação prevista: autenticação manual com uma conta descartável no laboratório, sem coletar arquivos.
- Indicadores: volume de falhas por usuário, sucesso posterior e eventos de bloqueio.
- Simulação correspondente: FTP, cinco eventos, com e sem limite.

### 2. DVWA — formulário web

- Hipótese: mensagens inconsistentes e tentativas sem limitação podem expor informações de autenticação.
- Preparação: acessar a aplicação somente no navegador da rede isolada, por meio de uma sessão de treinamento.
- Observação: comparar a resposta de erro genérica, a validação de credenciais de teste e a presença de limitação.
- Validação prevista: verificar se uma sessão legítima permanece acessível apenas após autenticação.
- Indicadores: falhas associadas à identidade, respostas genéricas, resultado do segundo fator.
- Simulação correspondente: Web, cinco eventos; adicionalmente, teste unitário da exigência de segundo fator.

### 3. SMB — enumeração e password spraying

- Hipótese: uma política que considera apenas falhas por usuário não identifica suficientemente tentativas em diversas identidades.
- Preparação: inventariar contas fictícias criadas para o estudo pelo console administrativo do laboratório. Não utilizar enumeração anônima de ambientes reais.
- Observação: comparar eventos de falha envolvendo nomes distintos com os de uma única identidade.
- Validação prevista: verificar permissões da conta de laboratório por uma sessão autorizada, sem acessar dados privados.
- Indicadores: quantidade de identidades com falhas na janela de análise, rejeições e alertas.
- Simulação correspondente: SMB, quatro eventos, com limite por conta e com correlação de múltiplas identidades.

## Limitações

O estudo não reproduz tráfego FTP, HTTP ou SMB, nem comportamento específico do Medusa. As evidências são da simulação autocontida; medições reais devem ser registradas separadamente quando o laboratório estiver disponível.
