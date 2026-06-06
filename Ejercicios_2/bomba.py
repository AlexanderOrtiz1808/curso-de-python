intentos=4

while intentos > 0:
    Pregunta= input("¿Qué cable vas a cortar?")
    if Pregunta== "Verde":
        print("¡Bomba desactivada, salvaste la ciudad!")
        break
    
    else:
        intentos -= 1
        print("Te equivocaste, te quedan", intentos, "intentos")
        
if intentos == 0:
      print("¡BOOOOM! La ciudad fue destruida.")


