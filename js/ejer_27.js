let mes = parseInt(prompt("Ingrese un numero de mes (1-12)"))

if (mes == 12 || mes == 1 || mes == 2) {
    console.log("La estacion es Invierno")
} else if (mes >= 3 && mes <= 5) {
    console.log("La estacion es Primavera")
} else if (mes >= 6 && mes <= 8) {
    console.log("La estacion es Verano")
} else if (mes >= 9 && mes <= 11) {
    console.log("La estacion es Otoño")
} else {
    console.log("Mes no valido")
}