usuario_correcto = "admin"
contrasena_correcta = "1234"

Usuarioingresado = input("ingrese su nombre de usuario: ")
contrasenaingresada = input("ingrese su contraseña: ")

if Usuarioingresado == usuario_correcto and contrasenaingresada == contrasena_correcta:
    print("acceso concedido")
else:
    print("Acceso denegado")