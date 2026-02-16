a = input()
b = input()

print(a+b)

# Todo input() é interpretado como uma string

c = int(input())
d = int(input())

print(c+d)

# Para mudar de string para integer precisamos usar a função - int(input())

"""
Essa parte de mudar de um tipo de variavel para outro tipo de variavel
é chamado de conversão de tipos. chamamos de CASTING
"""

e = float(input())
f = float(input())

print(e+f)

print("Sum of 'e' and 'b' is equal to: " + str(e + f))

print("Program that adds two nubers to each other")

a = int(input("First number: ")) # argumentos orientam o usario no input
b = int(input("Second number: "))

print("Sum of a", a, "and b", b, "is equal to:", a + b)

# a virgula é o separador padrão da função input, adicionando um espaço automaticamente