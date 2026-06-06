#listas
Animales = ["perro","gato","loro","cocodrilo"]
números= [12,14,9,0,67]

#recorriendo la lista animales
for animal in Animales:
    print(f"ahora si la variable animal es igual a: {animal}")

#recorriendo la lista de numeros y multipicandolo por 2
for numero in números:
    resultado= numero*2
    print(resultado)
    
for animal, numero in zip(Animales,números):
    print(f"recorriendo lista 1 : {animal}")
    print(f"recorriendo lista 2 : {numero}")
    
for num in range(12,13):
    print(num)
    
#forma no optima para recorrer una lista con su indice(no funciona para conjuntos)
for num in range(len(números)):
    print(números[num])

#forma correcta de recorrer numeron con enumerate
for num in enumerate(números):
    índice= num[0]
    valor= num[1]
    print(f"el índice es: {índice} y el valor es : {valor}")
    
#usando el for/else
for num in números:
    print(f"ejecutando el ultimo bucle, valor actual: {num}")
else:
    print("se acabo el bucle")
    
#todo lo anterior funciona igual para tuplas y conjuntos