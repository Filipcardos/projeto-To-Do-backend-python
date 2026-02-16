names = ["Marlon", "Maria Clara", "Kauã"]

nome = input("Diga o nome para ter acesso: ")


if nome in names:
    print("Acesso concedido!")

else:
    print("Acesso negado")

# Forma do professor

name = input("Diga o nome: ")
name = name.capitalize() #Aumenta o tamanho da primeira letra, exemplo - marlon -> Marlon

if name == "Maria Clara" or name == "Kauã" or name == "Marlon":
    print("Acess granted")
else:
    print("Access denied")