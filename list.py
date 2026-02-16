"""
Lista é um conjunto de elementos agrupados em python
de preferencia elementos do mesmo tipo no qual você pode acessar
e modificar qualquer elemento

sua sintaxe é "nome_lista = [elemento01, elemento02...]"
"""

names = ["Arkadiusz", "John", "Marlon", "Clarisse", "Peter"]

numbers = [1, 4, 51, 42, -5, 20]

numbers[5] = 30 #acessando e alterando um item da lista
numbers[-1] # Acessando o último elemento da lista

print(numbers[5])
print(names[-1])
print(names)

"""
Sempre que for printado desta forma ira exibir ["elementos", "Elemento"]
para reverte isso podemos escrever de outras formas, como com loop.
"""

for name in names:
    print(name)

print("Marlon" in names) # Caso o elemento estja, ira retornar True or False
print("Ana" in names)

print("\n")

if ("Marlon" in names):
    print(f"Hello, {names[2]}, GTA VI será lançado esse ano")