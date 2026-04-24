idade_cliente: int = 25

valor_compra: float = 500.0

tem_desconto_ativo: bool = True

compra_aprovada: bool = False

print("--- Análise de Crédito e Desconto ---")

# AND: ambas as condições devem ser verdadeiras

if valor_compra > 300 and idade_cliente > 21:

    print("Cliente elegível para análise de crédito especial.")

    compra_aprovada = True

# OR: pelo menos uma condição verdadeira

if valor_compra > 1000 or tem_desconto_ativo:

    print("Aplicando desconto automático na compra.")

# ELIF + NOT

elif not compra_aprovada:

    print("Compra não aprovada. Sugerir pagamento à vista.")

# ELSE

else:

    print("Compra aprovada sem benefícios adicionais.")