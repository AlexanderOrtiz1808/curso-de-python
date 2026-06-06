intentos = 3

while intentos > 0:
    # 1. Pídele al usuario la contraseña (como es texto, no necesitas el int() esta vez)
    clave = input("Ingresa tu contraseña: ")
    
    # 2. Comprobamos si le atinó
    if clave == "tuxpan24":
        print("¡Acceso Concedido, Ingeniero!")
        break  # ¡NUEVO PODER! Si la contraseña es correcta, rompemos el bucle y entramos.
    
    # 3. Si se equivoca, le quitamos un intento
    else:
        intentos -= 1
        print("Contraseña incorrecta. Te quedan", intentos, "intentos.")

# 4. Si se gastó todos los intentos y el contador llegó a 0
if intentos == 0:
    print("¡ALERTA! Sistema bloqueado por seguridad.")