A = {40, -2, 20, 13, 40, 20}

print(A)

A.add(24)
print(A)

lista = ["Marlon", "Douglas", "Klebersson", "Marlon"]
print(set(lista))

A.discard(40)
print(A)

# UNIÃO "|" -> Elementos dupilcados não repetem

a = {-2, 10, 40, 20}
b = {4, 7, 10, 20}

print(a|b)

# INTERSEÇÃO "&" -> Apenas elementos que estão nos dois ao mesmo tempo

print(a&b)

# DIFERENÇA "-" -> Apenas uma subtração mostrando apenas os elementos de A que não tem em B

print(a-b)

# XOR eXlusive OR (Remove interseções da união)

print(a^b)