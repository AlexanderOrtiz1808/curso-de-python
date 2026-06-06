# Le pedimos al usuario que nos de una frase
frase = input("decime una frase y yo te calculo cuanto tardarias si tuvieras que decirla: ")
#Creamos una lista con todas las palabras de la frase(se separa cada que haya un espacio en blanco)
palabras_separadas= frase.split(" ")
#Usamos len para ver la cantidad de caracteres que hay en la lista
cantidad_de_palabras = len(palabras_separadas)
#en caso de que escriba y dure mas de un minutos le mandamos esto
if cantidad_de_palabras > 120:
    print("tranquilo, bro. No es una biblia")
#calculamos cuantas palabras dijo y en cuanro tiempo tardaria en decirlas y se lo decimos
print(f"dijiste {cantidad_de_palabras} palabras, y tardarias {cantidad_de_palabras/2} segundos en decirlo")
print(f"Dalto tardaria solo {cantidad_de_palabras*100//2*1.3/100} segundos en decirlo")

