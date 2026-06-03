usuario_correcto = "pollito"
clave_correcta = "llopito123"

usuario = input("Ingrese el usuario: ")
clave = input("Ingrese la contraseña: ")

if usuario == usuario_correcto and clave == clave_correcta:
    print("Acceso permitido")
else:
    print("Usuario o contraseña incorrectos")
