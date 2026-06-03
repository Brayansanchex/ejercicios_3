lado1=float(input("Ingrese el primer lado del triángulo: "))
lado2=float(input("Ingrese el segundo lado del triángulo: "))
lado3=float(input("Ingrese el tercer lado del triángulo: "))
if (lado1 == lado2 and lado2 == lado3 ):
    print("Los lados forman un equilátero")
elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
    print("El triangulo es isosceles")
else:
    print("El triangulo es escaleno")
    