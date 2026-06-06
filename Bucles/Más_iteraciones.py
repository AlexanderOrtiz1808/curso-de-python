#creando las listas
Frutas= ["manzana","pera","sandía","platano","pepino","granada"]

cadena= "hola soy Alex"

numeros= [2,6,8,3,56]
#evitando que una fruta se consuma con la sentencia continue
for fruta in Frutas:
    if fruta== "granada":
            continue
    print(f"me voy a comer una:{fruta}")
          
#evitar que el bucle siga ejecutandose(el else no se ejecuta tampoco)
for fruta in Frutas:
    if fruta== "platano":
        break
    print(f"me voy a comer una:{fruta}")
else:
    print("se termino el ciclo")
    
#recorrer una cadena de texto
for letra in cadena:
    print(letra)
    
#for en varias lineas
numeros_duplicados= list()
for numero in numeros:
    numeros_duplicados.append(numero*2)
print(numeros_duplicados)

#for en una sola linea de codigo
numeros_duplicados= [x*2 for x in numeros]
print(numeros_duplicados)