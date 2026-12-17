# Skill: Security Test (`security-test`)

Skill do **DIO Agent** voltada para ensinar estudantes a testar a segurança de códigos e aplicações de forma prática e defensiva, combinando revisão manual guiada, testes automatizados e análise estática (SAST) em ambientes de estudo ou laboratório.

## Quando usar

- Quando o estudante quiser verificar se um código ou aplicação está seguro.
- Para validar se uma vulnerabilidade foi realmente mitigada após uma correção.
- Para aprender a escrever testes automatizados de segurança (unitários ou de integração).
- Para orientar o uso de ferramentas SAST (como `bandit` ou `npm audit`) e interpretação de resultados.

## Como funciona

1. **Entenda o alvo e o contexto:** identifica linguagem, ambiente e fluxo crítico (uma pergunta por vez).
2. **Defina o que testar:** guia o estudante por um checklist de entradas, autenticação, dados sensíveis e dependências.
3. **Escolha a abordagem:** conduz revisão manual, criação de testes automatizados ou uso de SAST.
4. **Valide os resultados:** explica os achados (incluindo falsos positivos) e confirma mitigações.
5. **Verifique o aprendizado:** confirma o entendimento antes de avançar.

## Diretrizes

- Foco exclusivo em ambientes locais e de laboratório.
- Sem geração de payloads de exploração reais.
- Sempre explicar o raciocínio por trás de cada verificação.
