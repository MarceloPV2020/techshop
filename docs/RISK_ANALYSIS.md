# Risk Analysis: cart.py vs checkout.py

## Escopo
Avaliação de risco considerando apenas:
- `src/cart.py`
- `src/checkout.py`

Critérios solicitados:
- Complexidade Ciclomática (CC)
- Frequência de Alteração (histórico Git)

## Metodologia
1. Calcular CC total por arquivo (soma da CC das funções).
2. Levantar frequência de alteração por arquivo (`git log`).
3. Levantar churn (linhas adicionadas/removidas por arquivo).
4. Calcular score de risco comparativo:

`Risco = 0.5 * CC_normalizada + 0.3 * Frequencia_normalizada + 0.2 * Churn_normalizado`

## Dados Coletados

### src/cart.py
- CC total: **11**
- Commits com alteração no arquivo: **1**
- Churn: **62 add / 0 del** (total **62**)

### src/checkout.py
- CC total: **18**
- Commits com alteração no arquivo: **2**
- Churn: **206 add / 93 del** (total **299**)

## Score de Risco (normalizado)
- `cart.py`: **0.50**
- `checkout.py`: **1.00**

## Conclusão
O módulo com maior probabilidade de falhar no próximo deploy é **`src/checkout.py`**.

Justificativa:
- Maior complexidade ciclomática.
- Maior frequência de alterações.
- Maior churn de código, incluindo refatoração relevante.
