
#Promedio de duraciones


otros_cursos_min = 2.5
otros_cursos_max = 7
otros_cursos_promedio = 4
Dalto_curso = 1.5

#Duracion de crudos
crudo_promedio = 5
crudo_dalto= 3.5

#Diferencias de duración

diferencia_con_min = 100-(Dalto_curso/otros_cursos_min*100)
diferencia_con_max = 100-Dalto_curso*1000//otros_cursos_max/10
diferencia_con_promedio = 100-(Dalto_curso/otros_cursos_promedio*100)

#calculando el porcentaje vacio removido
tiempo_vacio_promedio = 100-otros_cursos_promedio*1000//crudo_promedio/10
tiempo_vacio_dalto = 100-Dalto_curso*1000//crudo_dalto/10
#mostrando las diferencias de duración
print("Mira")
print(f" -el curso de dalton dura un {diferencia_con_min} % menos que el mas rápido")
print(f" -el curso de dalton dura un {diferencia_con_max} % menos que el mas lento")
print(f" -el curso de dalton dura un {diferencia_con_promedio} % menos que el mas promedio")
print("..........")
#mostrando la cantidad de vacios que se remueven
print(f"el porcentaje de tiempo vacio es de {tiempo_vacio_promedio}% respecto al promedio")
print(f"el porcentaje de tiempo vacio es de {tiempo_vacio_dalto}% respecto a dalto")
print("..........")
#mostrando diferencias si los cursos duraran 10 horas
print(f"ver 10 horas de este cursos equivale a ver {otros_cursos_promedio*1000//Dalto_curso/100} horas de otros cursos")
print(f"ver 10 horas de otros cursos equivale a ver {Dalto_curso*1000//otros_cursos_promedio/100} horas del curso de dalto")
print("..........")