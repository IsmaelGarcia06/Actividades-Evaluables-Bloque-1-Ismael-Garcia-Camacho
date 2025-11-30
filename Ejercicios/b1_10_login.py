usuario_registrado = ""
contrasena_registrada = ""

while True:
    print("\n¿Qué quieres hacer? [1] Registrarse [2] Iniciar sesión [3] Salir: ", end="")
    opcion = input()

    if opcion == "1":
        print("Introduce un nombre de usuario: ", end="")
        usuario = input()

        if len(usuario) < 3 or "@" not in usuario or (".com" not in usuario and ".es" not in usuario and ".net" not in usuario):
            print("Usuario no válido")
            continue

        print("Introduce una contraseña: ", end="")
        contrasena = input()

        if len(contrasena) < 8:
            print("Contraseña insegura. Debe tener al menos 8 caracteres")
            continue

        tiene_mayuscula = False
        tiene_numero = False
        tiene_simbolo = False

        for char in contrasena:
            if char.isupper():
                tiene_mayuscula = True
            if char.isdigit():
                tiene_numero = True
            if not char.isalnum():
                tiene_simbolo = True

        if not tiene_mayuscula or not tiene_numero or not tiene_simbolo:
            print("Contraseña insegura. Debe tener mayúscula, número y símbolo")
            continue

        usuario_registrado = usuario
        contrasena_registrada = contrasena
        print("Usuario registrado con éxito")

    elif opcion == "2":
        if usuario_registrado == "":
            print("No hay usuarios registrados")
            continue

        print("Introduce tu usuario: ", end="")
        usuario = input()

        if usuario != usuario_registrado:
            print("Usuario no existe")
            continue

        intentos = 0
        while intentos < 3:
            print("Introduce tu contraseña: ", end="")
            contrasena = input()

            if contrasena == contrasena_registrada:
                print("Acceso concedido. Bienvenido, " + usuario)
                break
            else:
                intentos += 1
                print("Acceso denegado. Intento " + str(intentos) + "/3")

        if intentos == 3:
            print("Demasiados intentos fallidos. Regresando al menú principal")

    elif opcion == "3":
        print("¡Hasta pronto!")
        break

    else:
        print("Opción no válida")