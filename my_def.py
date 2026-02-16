def hello():
    print("Aprendi a criar minha própria função personalizada!!!")

hello()

def calcular_soma(a, b): # Função personalizada com parâmetros
    print(a + b)

calcular_soma(4, 5)
"""
Para cada parâmetro precisamos chamar os argumentos quando a função é chamada
"""

"""
As vezes precisamos adicionar a palavra-chave especial RETURN,
para sair da função e retornar um valor. Se você não explicitar ao python para sair
o python retornará NONE Por padrão.
"""

def soma(num1, num2):
    return num1 + num2

minha_soma = soma(4, 6)
print(minha_soma)

# Por padrão uma função retorna NONE