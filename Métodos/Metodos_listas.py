#creanado una lista con list
lista = list(["hola",23,"sí"])

#devulve la cadintidad de elemntos de la lista
cantidad_elementos = len(lista)

#agregando un elemento a la lista 
lista.append("buenas noches")
#agregando un elemento a la lista con un indice especifico
lista.insert(1,"Alex")
#agregando varios elemento a la lista
lista.extend(["wakung", 44])
#eliminando un elemento de la lista por indice
lista.pop(-2) #-1 para elimir el ultimo elemnto de la lista, -2 para eliminar el penultimo elemento
#removiendo un elemento de la lista por su valor
lista.remove("hola")
#eliminando todos los elementos de la lista
#lista.clear()

#ordena la lista(si usamos reverseTrue lo ordena en reversa)
lista2= ([2,0,5,6])
lista2.sort()
#invirtinedo el orden de los elementos de la lista
lista.reverse()

print(lista)