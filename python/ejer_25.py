print("MENU")
print("1. Saludar")
print("2. Fecha")
print("3. Salir")

opcion = int(input("Seleccione una opcion: "))

if opcion == 1:
    print("Hola, bienvenido")
elif opcion == 2:
    print("Fecha simulada: 08/05/2026")
elif opcion == 3:
    print("Saliendo del programa")
else:
    print("Opcion no valida")

tipo = int(input("Ingrese el tipo de cliente (1=VIP, 2=Normal): "))
compra = float(input("Ingrese el valor de la compra: "))

if tipo == 1:
    descuento = compra * 0.20
    print("Cliente VIP")
elif tipo == 2:
    descuento = compra * 0.05
    print("Cliente Normal")
else:
    descuento = 0
    print("Tipo de cliente no valido")

total = compra - descuento

print("Descuento:", descuento)
print("Total a pagar:", total)