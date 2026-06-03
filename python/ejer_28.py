nota = float(input("Ingrese la nota (0-5): "))

if nota >= 4.5 and nota <= 5:
    print("Excelente")
elif nota >= 4 and nota < 4.5:
    print("Bueno")
elif nota >= 3 and nota < 4:
    print("Aprobado")
elif nota >= 0 and nota < 3:
    print("Reprobado")
else:
    print("Nota no valida")
