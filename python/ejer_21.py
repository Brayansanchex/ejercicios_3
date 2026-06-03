edad = int(input("Ingrese su edad: "))

if edad >= 0 and edad <= 12:
    print("Usted es un niño")
elif edad >= 13 and edad <= 17:
    print("Usted es joven")
elif edad >= 18 and edad <= 59:
    print("Usted es adulto")
else:
    print("Usted es un adulto mayor")