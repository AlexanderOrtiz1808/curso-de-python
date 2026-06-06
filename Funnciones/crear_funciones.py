#creando una función simple
#def saludo():
    #print("hola,muy buenos dias Alex")
#ejecutando la funmcion simple
#saludo()

def saludar(nombre,sexo):
    sexo = sexo.lower()
    if (sexo== "mujer"):
        adjetivo= ("querida")
    elif (sexo == "hombre"):
        adjetivo= "caballero"
    else:
        adjetivo= "amor"
    print(f"saludos {adjetivo} que tal tu día {nombre}")
saludar("Alex", "hombre")

# crear una funcion que nos retorne valores
def crear_contraseña_random(num):
    chars = "abcdefghij"
    num_entero = str(num)
    num = int(num_entero[0])
    c1 = num - 2
    c2 = num
    c3 = num - 5
    contraseña = f"{chars[c1]}{chars[c2]}{chars[c3]}{num*2}"
    return contraseña

password= crear_contraseña_random(1) 
print(password)