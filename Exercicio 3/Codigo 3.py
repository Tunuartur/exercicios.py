# Variável global: acessível em qualquer parte do script

variavel_global: str = "Configuração Padrão da Loja"

# Função que utiliza variável local e acessa a global

def analisar_venda(valor_venda: float) -> None:

    # Variável local: existe apenas dentro desta função

    mensagem_analise: str = f"Analisando venda de R$ {valor_venda:.2f}"

    print(f"{mensagem_analise}")

    print(f"Configuração: '{variavel_global}'")

# Chamada da função

analisar_venda(450.75)