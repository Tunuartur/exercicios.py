# Operador IN: verifica pertencimento em uma sequência

categorias_validas: list = ["eletrônicos", "jogos", "acessórios"]

categoria_produto: str = "jogos"

if categoria_produto in categorias_validas:

    print(f"Categoria '{categoria_produto}' é válida para venda.")

else:

    print(f"Categoria '{categoria_produto}' não encontrada.")

# Operador IS: compara identidade de objetos na memória

objeto_a: list = [1, 2, 3]

objeto_b: list = [1, 2, 3] # mesmo valor, objeto diferente

objeto_c: list = objeto_a # aponta para o mesmo objeto

print(f"objeto_a == objeto_b : {objeto_a == objeto_b}") # True

print(f"objeto_a is objeto_b : {objeto_a is objeto_b}") # False

print(f"objeto_a is objeto_c : {objeto_a is objeto_c}") # True