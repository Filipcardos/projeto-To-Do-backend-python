"""
O loop FOR em python é o loop que vai executar
determinada ação e retornar uma lista de um intervalo determinado
um RANGE.

diferente do WHILE que é executado inifitamente até a condição
ser verdadeira.
"""

#----- mostrar todos os 100 primeiros números pares
numero = 0
for i in range(0, 200): # o último valor, nesse caso 200 nunca é incluído no retorno final
    if (i % 2 == 0):
        numero += 1
        print(f"{i} É o {numero}º número par!")