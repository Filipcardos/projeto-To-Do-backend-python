soma = 0
for i in range(0, 5):
    entrada_valida = False
    while entrada_valida != True:
        try:
            n = int(input("Forneça um número: "))
            entrada_valida = True
        except:
            print("Entrada invalida, tente novamente")

    soma += n
print(soma)


