
# Operação aritmética: valor total do estoque

PRECO_UNITARIO: float = 50.0
QUANTIDADE_ESTOQUE: int = 10

valor_total_estoque: float = PRECO_UNITARIO * QUANTIDADE_ESTOQUE

print(f"Valor total do estoque: R$ {valor_total_estoque:.2f}")

# Operação de porcentagem: cálculo do imposto

PERCENTUAL_IMPOSTO: float = 15.0 # 15%

valor_imposto: float = valor_total_estoque * (PERCENTUAL_IMPOSTO / 100)

print(f"Valor do imposto ({PERCENTUAL_IMPOSTO}%): R$ {valor_imposto:.2f}")