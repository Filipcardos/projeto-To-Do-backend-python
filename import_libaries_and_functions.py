print(abs(-4)) # Sempre retornará o valor absoluto de um número, ou seja, negativo vira positivo.


"""
abs() - Ela sempre retornará o valor absluto de um número.
para usarmos funções, sempre colocamos o nome da função, seguida
de parenteses e o argumento dentro dos parenteses.

As funções são comandos que foram progamadas por outros programadores
ou até por você e possuem inúmeras utilidades

"""

help(abs)

"""
help() - A função help em python, explica como uma função funciona
e nos ajudar na criação do código.
"""

# importando bibliotecas

import math
print(math.sqrt(4))

"""
Importando dessa forma precisamos colocar o .sqrt() ou seja
sempre precisametos do "." ponto para que funcione
"""

from math import sqrt

print(sqrt(4))

"""
importando desta forma sempre poderemos criar a função direta
sem necessidade de escrever a biblioteca seguida de um "."

como era antes, ex - math.sqrt()

assim, podemos fazer - sqrt()
"""

#Importando todas as funções de uma biblioteca

from math import * # O * importa todas as funções de uma biblioteca para poupar trabanlho

"""
importando usando o *
podemos escrever as funções sem ser no modelo - math.sqrt
podemos escrever a função diretamente - sqrt()
"""