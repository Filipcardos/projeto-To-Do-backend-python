
#------- AND as duas condições precisam ser verdadeiras para que seu resultado seja True

number = int(input("Escreva um número e direi se ele está entre 1 e 10: "))

if (number > 1 and number < 10):
    print("Esta entre 1 e 10")

#------- OR apenas uma entre as duas condições precisam ser verdadeira para que seu resultado seja TRue

number2 = int(input("Forneça um segundo número e diremos se ele é maior que 1 ou igual a 5: "))

if (number2 > 1 or number2 == 5):
    print("Número maior que 1 ou igual a 5")
