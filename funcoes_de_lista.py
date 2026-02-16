list1 = [54, 7, -2, 20, 7]
list2 = ["Marlon", "Filho"]


print(len(list1))

list1.append(10)
print(list1)

list1.extend(list2)

print(list1)

list1.insert(2,50)
print(list1)

print(list1.index(54))
print(list1.index(7))

desordenada = [9, 15, 45, 3, 2, 45, 7, 7, 78, 34, 7]
desordenada.sort()
print(desordenada)

#desordenada.sort(reverse=True)
#print(desordenada)

print(max(desordenada))
print(min(desordenada))

print(desordenada.count(7))

desordenada.pop()
print(desordenada)

desordenada.remove(7)
print(desordenada)

desordenada.reverse()
print(desordenada)

desordenada.clear()
print(desordenada)

