lado1 = 54
lado2 = 54
lado3 = 54
if (lado1 == lado2 && lado2 == lado3) {
    console.log("El triangulo es equilatero")
} else if (lado1 == lado2 || lado1 == lado3 || lado2 == lado3) {
    console.log("El triangulo es isosceles")
} else {
    console.log("El triangulo es escaleno")
}