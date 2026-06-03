let nota = parseFloat(prompt("Ingrese la nota (0-5)"))

if (nota >= 4.5 && nota <= 5) {
    console.log("Excelente")
} else if (nota >= 4 && nota < 4.5) {
    console.log("Bueno")
} else if (nota >= 3 && nota < 4) {
    console.log("Aprobado")
} else if (nota >= 0 && nota < 3) {
    console.log("Reprobado")
} else {
    console.log("Nota no valida")
}