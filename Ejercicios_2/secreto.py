intentos= 5
while intentos >0:
    Pregunta= int(input("Adivina el número secreto "))
    if Pregunta== 7:
        print("¡Felicidades, le atinaste!")
        break
    elif Pregunta > 7:
        intentos -=1
        print("Te pasaste, el número es más bajo. Te quedan",intentos, "intentos")
    else:
        intentos -=1
        print("Muy abajo, el número es más alto. Te quedan", intentos, "intentos")
if intentos== 0:
    print("Se te acabaron los intentos. El número secreto era 7")


    
    