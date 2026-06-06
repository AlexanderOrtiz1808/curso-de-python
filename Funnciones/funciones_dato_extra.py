#creando una función de 3 parametros
def frase(nombre,apellido,adjetivo):
    return(f"Hola {nombre} {apellido}, tu eres muy {adjetivo}")

frase_querida= frase("Alex","Ortiz","Listo")
print(frase_querida)

#creando una función con un parametro opcional y uno por defecto
def frase(nombre,apellido,adjetivo= "normal"):
    return(f"Hola {nombre} {apellido}, tu eres muy {adjetivo}")

frase_querida= frase("Alexander","Ortiz Ochoa")
print(frase_querida)