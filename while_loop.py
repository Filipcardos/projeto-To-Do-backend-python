"""
A função WHILE é executada até que a função dentro dele seja verdadeira.
"""

number = 5

while number >=0:
    print(number)
    number -= 1


#----- EXERCISE
result = 0
i = 0

while i < 4:
    nb = int(input("Please give me the number: "))
    result +=nb
    i += 1
print("The result of adding numbers is: ", result)