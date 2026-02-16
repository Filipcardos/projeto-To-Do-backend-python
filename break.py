"""
BREAK é uma ótima função para sair do loop
quando chamado ele encerra o loop completamente
"""

soma = 0

for i in range(3):
    x = int(input("Me dê um número positivo: "))
    if (x > 0):
        soma += x
    else:
        print("Erro!!! Você não forneceu um número positivo")
        break

    print(f"A soma atual é: {soma}")

"""
O CONTINUE ele não encerro loop, ele retorna o loop do começa, saindo de onde foi chamado
até o inicio novamente do loop
"""


print("\nCONTINUE exemplo")

result = 0
i = 0

while i < 3:
    x = int(input("Me dê um número positivo: "))
    if (x > 0):
        result += x
    else:
        print("Erro!!! Você não forneceu um número positivo")
        continue
    i += 1

    print(f"A soma atual é: {result}")