diccionario = {
    "art": "arte",
    "car" : "carro",
    "root" : "raiz",
    "school": "escuela"
    }
#nos devulve un objeto dict_item
claves = diccionario.keys()
#obtenierndo un elemento con get(no me da una excepcion, y sino encuentra el elemento de da un none)
Buscar = diccionario.get("art")
#eliminando todo del diccionario
#diccionario.clear()

#eliminando un elemento del diccionario
diccionario.pop("car")
#obteniendo un elemento dic_items iterable
diccionario_iterable = diccionario.items()
print (diccionario_iterable)