"""
print("Calculadora de dois números")
first_number = int(input("Informe o primeiro número: "))
second_number = int(input("Informe o segundo número: "))

choose_operation = input("Escolhe a operação: ")

if choose_operation == '+':
    print(f"A soma de {first_number} + {second_number} é igual a: {first_number + second_number}")

elif choose_operation == '-':
    print(f"A subtração de {first_number} - {second_number} é igual a: {first_number - second_number}")

elif choose_operation == '*':
    print(f"A multiplicação de {first_number} * {second_number} é igual a: {first_number * second_number}")

elif choose_operation == '/':
    print(f"A somadivisão de {first_number} / {second_number} é igual a: {first_number / second_number}")
else:
    print("Essa não é uma operação válida")

"""

#--------------- CALCULADORA DO PROFESSOR

menuOption = int(input("1- ADD, 2- SUBTRACT, 3- MULTIPLY, 4- DIVIDE: "))

firstNumber = int(input("First number: "))
secondNumber = int(input("Second Number: "))

if (menuOption == 1):
    print(firstNumber + secondNumber)

elif (menuOption == 2):
    print(firstNumber - secondNumber)

elif (menuOption == 3):
    print(firstNumber * secondNumber)

elif (menuOption == 4):
    if (secondNumber == 0):
        print("Não é possivel fazer divisão por zero.")
    else:
        print(firstNumber / secondNumber)


else:
    ("Operação invalida")