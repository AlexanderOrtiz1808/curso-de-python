numeros = [2,8,45,7,34]


#encontrando el numero mayor de una lista

numero_mayor = max(numeros)
#print(f"el numero mayor de la lista es:{numero_mayor}")

#encontrando el  numero menor de la lista

numero_menor = min(numeros)
#print(f"el numero menor de la lista es: {numero_menor}")

#redondeando decimales
redondeando_numeros = round(5000.4678,2)

#retorna false -> 0,vacio, ninguno, none/ True-> cualquier cadeana y numeros diferentes a 0, o datos no vacio
resultado_bool = bool(None)

#retorna true si todos los datos son verdaderos
retorno_all = all([8,"hola",True])

#suma de todos los valores en un iterable
suma_de_valores = sum(numeros)
print(suma_de_valores)
