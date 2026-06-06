#creando una lista ( se puede modificar)
lista = ["Alex", 18,"diciembre",2007, True]

#creando una tupla ( no se puede modificar)
tupla = ("Alex", 18,"diciembre",2007, True)

# esto es valido
lista[3] = 2008

# esto no es valido
#tupla[3]= 2008

#creando un conjunto  (set) no se accede a datos por indice y no se aceptan duplicados

conjunto = {"Alex", 18,"diciembre",2007, True}
print(lista[2])

# creando un diccionario (dict)
dict = {
    "nombre" : "Alex",
    "edad" : 17,
    "altura" : "1.8 m",
    "apellido" : "ortiz",
    "estado" : "feliz"
}
print(dict["edad"])