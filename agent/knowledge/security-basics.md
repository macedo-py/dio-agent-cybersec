# Conceitos Básicos de Segurança

Referência rápida para manter as análises do agente consistentes e fáceis de entender.

## Vulnerabilidade, Ameaça e Risco
- **Vulnerabilidade:** é a brecha no código, na configuração ou no processo (ex.: concatenar input do usuário direto no SQL ou deixar SSH aberto para qualquer IP).
- **Ameaça:** é quem ou o que pode aproveitar essa brecha (um atacante, um script automatizado, um malware ou até erro humano).
- **Risco:** é a chance real de a ameaça explorar a brecha combinada com o tamanho do estrago que isso causaria.

## Tríade CID
- **Confidencialidade:** só quem tem permissão consegue ver os dados.
- **Integridade:** os dados não são alterados sem autorização.
- **Disponibilidade:** o sistema continua no ar e acessível quando precisa ser usado.

## Boas práticas do dia a dia
- **Queries parametrizadas:** nunca juntar texto digitado pelo usuário direto na consulta SQL.
- **Não confiar em input:** validar e limitar tudo o que vem de fora.
- **Menor privilégio:** cada usuário ou serviço só deve ter a permissão mínima para funcionar.
- **Camadas de defesa:** não depender só de uma barreira — combinar código seguro, firewall, logs, MFA e backup.
- **Manter o básico em dia:** atualizar o sistema, desativar serviços que não usa e testar sempre em ambiente de laboratório.
