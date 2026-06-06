#creando un diccionario con dict()
diccionario = dict(hola = "buenos días", nombre = "Alexander")

#las listas no puedesn se claves si usamos frozenset para meter conjuntos
diccionario = {frozenset(["Alex","Apellido"]): "jajaja"}

#creando diccionario con fromkeys() valor por defecto none
diccionario = dict.fromkeys(["Hola","Buenos días"])
#creando diccionario con fromkeys() cambiando el valor por defecto a "no sé"
diccionario = dict.fromkeys(["Hola","Buenos días"], "no sé")

print(diccionario)
