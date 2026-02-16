name = "Marlon"
lastName = "Ambrósio"

fullName = name + " " + lastName

longString = """Esse é um grande e longo texto que temos aqui
posso agora escrever grandes textos aqui dentro sem preocupações
quanto as quebras de linha, no entanto os ENTERS dados vão ir juntos"""

newLongString = "Posso escrever um grande texto a" \
"e ele será exibido ignorando os espaços que dou dentro do " \
"IDE"

print(fullName)
print(longString[0])
print(newLongString)

"""
S A M P L E
0 1 2 3 4 5

Em python, sempre começamos a contar as letras do texto do indice 0
e não do indice 1
"""
print(name[0])
print(name[-1])
#para acessar o ultimo elementos digitamos [-1]
print(name[:-3])
