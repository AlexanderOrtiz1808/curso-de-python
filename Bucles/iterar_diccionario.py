diccionario={
    "nombre": "Alex",
    "apellido": "Ortiz",
    "edad": 17
}
#recorriendo diccionario  para obtener clave 
for key in diccionario:
    print(f"la clave es:{key}")
    
#recorriendo diccionario con items() para obtener clave y valor
for dato in diccionario.items():
    key=dato[0]
    valor=dato[1]
    print(f"la clave es:{key} y el valor es {valor}")