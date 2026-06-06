
multiplicar_x2= lambda x : x*2

print(multiplicar_x2(6))


numeros = [1,2,3,4,5,6,7,8,9,11,13,14,15,20]

# Filtramos usando un lambda directamente. 
# "Para cada x, déjalo pasar solo si x % 2 == 0"
pares_de_verdad = list(filter(lambda x: x % 2 == 0, numeros))

print(pares_de_verdad)