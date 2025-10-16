# Sistema de Pedidos Online
# Peça o valor total do pedido e o método de entrega: "retirada" ou "entrega".

# Se for entrega e o valor for menor que R$ 50, cobre taxa de R$ 10.

# Caso contrário, o frete é grátis.
# Mostre o valor final a pagar.

valor = float(input("Insira o valor da compra: "))
metodo = input("Escolha o método de entrega (Retirada, entrega): ")

if metodo == "entrega" and valor < 50:
    print(f"Cobramos uma taxa de 10$ para entregas de menos de 50$, o valor total é {valor + 10}")
else:
    print(f"Entrega grátis! o valor total é {valor}")