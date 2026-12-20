# Fundamentos de segurança da informação e AppSec

Material de referência para o DIO Agent apoiar análises defensivas. Os conceitos abaixo ajudam a organizar o raciocínio; não substituem evidências do ambiente analisado.

## Conceitos essenciais

- **Ativo:** dado, sistema, aplicação, serviço, dispositivo ou processo que precisa ser protegido.
- **Ameaça:** circunstância ou agente capaz de causar dano a um ativo.
- **Vulnerabilidade:** fraqueza em software, configuração, processo ou controle que pode ser explorada ou provocar falha.
- **Risco:** combinação entre a probabilidade de um evento ocorrer e o impacto caso ocorra. Risco depende do contexto, não apenas do nome da vulnerabilidade.
- **Exploração:** uso de uma fraqueza para produzir um efeito não autorizado ou indesejado.
- **Controle de segurança:** medida preventiva, detectiva ou corretiva que reduz probabilidade, impacto ou tempo de resposta.
- **Superfície de ataque:** conjunto de pontos pelos quais um ativo pode ser alcançado ou influenciado.

## Tríade CIA

A tríade CIA resume três objetivos fundamentais:

| Pilar | Objetivo | Exemplo de falha |
|---|---|---|
| Confidencialidade | Somente pessoas e sistemas autorizados acessam a informação. | Exposição de dados pessoais por controle de acesso incorreto. |
| Integridade | Dados e sistemas permanecem corretos e não são alterados indevidamente. | Alteração de registros por SQL Injection. |
| Disponibilidade | Sistemas e dados ficam acessíveis quando necessários. | Serviço indisponível por falha operacional ou ataque de negação de serviço. |

Uma vulnerabilidade pode afetar mais de um pilar. Descreva o efeito real, sem presumir que toda falha compromete os três.

## Avaliação de risco

Para uma triagem inicial, o projeto usa:

`Risco = Probabilidade (1–5) × Impacto (1–5)`

- 1–4: Baixa
- 5–9: Moderada
- 10–16: Alta
- 17–25: Crítica

Essa matriz é uma convenção didática deste projeto, não uma escala oficial CVSS. CVSS deve ser calculado com seus vetores e versão apropriados quando houver dados suficientes. A classificação deve explicar premissas, exposição, privilégios necessários, complexidade, alcance e controles existentes.

## Identificadores e referências

- **CWE:** catálogo de tipos comuns de fraquezas de software. Exemplo: CWE-89 corresponde à neutralização inadequada de elementos especiais usados em comandos SQL (SQL Injection).
- **CVE:** identificador público de uma vulnerabilidade específica divulgada.
- **CVSS:** sistema para comunicar características e severidade técnica de vulnerabilidades.
- **OWASP:** comunidade e material de referência para segurança de aplicações, incluindo prevenção de SQL Injection.
- **MITRE ATT&CK:** base de conhecimento de táticas e técnicas observadas em comportamentos adversários. ATT&CK descreve comportamento; não substitui CWE nem classifica sozinho a gravidade de uma falha.

## Boas práticas de AppSec

### Desenvolvimento

- Use consultas parametrizadas/prepared statements para dados inseridos em SQL.
- Valide dados no servidor de acordo com regras de negócio; não confie apenas na validação do navegador.
- Aplique autenticação e autorização em cada operação sensível.
- Use codificação contextual de saída para reduzir XSS.
- Armazene senhas com algoritmos apropriados para hashing de senha, como Argon2id, bcrypt ou PBKDF2 com parâmetros atuais.
- Nunca coloque senhas, tokens, chaves privadas ou segredos em código, logs ou repositórios.
- Trate erros sem expor detalhes internos a usuários finais.
- Mantenha dependências atualizadas e revise suas origens.

### Infraestrutura e operação

- Aplique menor privilégio a usuários, serviços e contas de banco de dados.
- Exponha somente serviços necessários e restrinja a administração por rede e identidade.
- Use MFA, gestão de patches, segmentação, backups testados e monitoramento.
- Centralize logs com retenção e controle de acesso, evitando registrar segredos.
- Separe desenvolvimento, homologação e produção.
- Tenha processo de resposta a incidentes e teste os procedimentos de recuperação.

### Processo de análise

1. Confirme autorização, escopo e janela de teste.
2. Identifique ativos, versões, exposição e dados processados.
3. Reúna evidências reproduzíveis sem coletar dados desnecessários.
4. Relacione a fraqueza a CWE/OWASP quando adequado.
5. Avalie probabilidade e impacto no contexto.
6. Corrija a causa raiz e valide com testes de regressão.
7. Documente risco residual e limitações.

## Exemplo conceitual: SQL Injection

Ocorre quando a aplicação mistura dados não confiáveis com a estrutura de uma consulta SQL. O banco pode interpretar parte da entrada como sintaxe, alterando a intenção da consulta.

A defesa primária é separar estrutura e dados usando consultas parametrizadas. Filtros de caracteres e escape manual não substituem parâmetros. A conta do banco também deve ter apenas os privilégios necessários.

## Referências oficiais

- OWASP SQL Injection Prevention Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html
- OWASP Query Parameterization Cheat Sheet: https://cheatsheetseries.owasp.org/cheatsheets/Query_Parameterization_Cheat_Sheet.html
- MITRE ATT&CK T1190: https://attack.mitre.org/techniques/T1190/
- MITRE ATT&CK: https://attack.mitre.org/
- CWE: https://cwe.mitre.org/
- NIST Cybersecurity Framework: https://www.nist.gov/cyberframework
