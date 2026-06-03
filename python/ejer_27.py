mes = int(input("Ingrese un numero de mes (1-12): "))

if mes == 12 or mes == 1 or mes == 2:
    print("La estacion es Invierno")
elif mes >= 3 and mes <= 5:
    print("La estacion es Primavera")
elif mes >= 6 and mes <= 8:
    print("La estacion es Verano")
elif mes >= 9 and mes <= 11:
    print("La estacion es Otoño")
else:
    print("Mes no valido")