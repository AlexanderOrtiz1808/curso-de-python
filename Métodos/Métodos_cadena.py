cadena1 = "hola, Alex"
cadena2 = "bienvenido"
cadena3 = "¿como estas?"

resultado = dir(cadena1)

# DATO + . + MEDTODO + () 
# upper conviete a mayusculas
resultado2 = cadena1.upper()
#lower convierte en minusculas
resultado3 = cadena1.lower()

#primera letra en mayuscula .capitalize
resultado1 = cadena2.capitalize()

#buscamos una cadena en otra cadena, sino hay coincidencias deuelve -1
busque_find = cadena1.find("Alex")
#buscamos una cadena en otra cadena, sino hay coincidencia nos da un excepcion
buscamos_index = cadena1.index("o")
#si es numerico devolvemos True, sino Flase
es_numerico = cadena1.isnumeric()
#si es alfanumerico devolvemos True sino False
es_alfanumerico = cadena1.isalpha()
#contamos las coincidencias de una cadena dentro de una cadena,devuelve la cantidad de coincidencias
contar_coincidencias = cadena1.count("a")
#contamos cuantos caracteres tiene una cadena
contar_caracteres = len(cadena1)
#verificamos que una cadena empiece con otra cadena dada, si es asi da True sino False
empieza_con = cadena1.startswith("ho")
#verificamos que una cadena termine con otra cadena dada, si es asi da True sino False
termina_con = cadena1.endswith("ex")
#si el valor 1 se encuentra se encuentra en la cadena original, remplaza el valor 1 de la misma por el valor 2
cadena_nueva = cadena1.replace("ho","Ho")
#separar cadenas con la cadena que le pasemos, genera una lista
cadena_separada= cadena1.split(",")

print(contar_caracteres)

  