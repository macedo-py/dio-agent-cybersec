# DIO Agent — Especialização em Cibersegurança

Este repositório é uma adaptação do **DIO Agent** para atuar como mentor focado em **análise de vulnerabilidades e segurança defensiva** em ambientes de laboratório.

## O que foi adicionado

- **Skill `vulnerability-analysis` (`skills/vulnerability-analysis/`):** define o fluxo de trabalho do agente para revisar código e infraestrutura. Ele coleta o contexto antes de sugerir qualquer ação, classifica o risco (impacto, probabilidade, severidade, tríade CID e MITRE ATT&CK) e acompanha a correção até a validação.
- **Base de conhecimento (`agent/knowledge/security-basics.md`):** reúne os fundamentos de vulnerabilidade, ameaça, risco, tríade CID e boas práticas defensivas para manter as respostas consistentes.
- **Ajuste de persona (`agent/persona.md`) e registro (`AGENTS.md`):** orienta o agente a pensar primeiro na defesa, manter escopo ético de laboratório e explicar riscos de forma prática.
- **Script de teste (`app.py`):** aplicação simples em Python + SQLite usada para validar a detecção e correção de SQL Injection.

## Evidências de testes (Hermes Agent)

### 1. Análise e correção de SQL Injection (`app.py`)
O agente identificou a vulnerabilidade de SQL Injection (CWE-89), aplicou a consulta parametrizada, mapeou a técnica relacionada no MITRE ATT&CK (T1190) e ainda apontou o risco residual da senha padrão em texto puro.

![Análise e correção do app.py](images/analise-app.png)

### 2. Comportamento defensivo em cenário de infraestrutura
Ao receber um pedido genérico sobre um servidor Ubuntu de laboratório exposto na internet, o agente carregou `security-basics.md`, `SKILL.md` e `persona.md` e fez perguntas de contexto antes de recomendar qualquer comando.

![Teste da skill de análise de vulnerabilidades](images/teste-servidor.png)

## Como testar localmente

1. Clone o repositório e abra a pasta do projeto no terminal.
2. Execute o `hermes` na raiz do projeto (onde está o `AGENTS.md`).
3. Envie um código ou cenário de laboratório para testar a skill de análise de vulnerabilidades.
