"""
Dicionarios são como listas ou tuplas,
nos permitem armazenar uma grande quantidade de valores.
mas nesse caso, adicionamos um elemento chave e um dado associado
a esse elemento chave.

"""

rooms = {49: "Marlon Ambrósio", 69: "Laylla"}

print(rooms[49])
print(rooms)
rooms[49] = "Luiz Gustavo"
rooms[55] = "windersson"
print(rooms)

"""
Todas as chaves precisam ser unicas, se não o sisteam
sobrescreve. Os valores pode até se repetir, dadas as chaves
únicas
"""

rooms.update({555:"Kauã Dourado", 27: "Kauanny Paiva"})
print(rooms)
del(rooms[555])
print(rooms)

rooms.pop(55)
print(rooms)