console.log("MENU")
console.log("1. Saludar")
console.log("2. Mostrar fecha")
console.log("3. Salir")

let opcion = parseInt(prompt("Seleccione una opcion"))

if (opcion == 1) {
    console.log("Hola, bienvenido")
} else if (opcion == 2) {
    console.log("Fecha simulada: 08/05/2026")
} else if (opcion == 3) {
    console.log("Saliendo del programa")
} else {
    console.log("Opcion no valida")
}

let tipo = parseInt(prompt("Ingrese el tipo de cliente (1=VIP, 2=Normal)"))
let compra = parseFloat(prompt("Ingrese el valor de la compra"))

let descuento = 0

if (tipo == 1) {
    descuento = compra * 0.20
    console.log("Cliente VIP")
} else if (tipo == 2) {
    descuento = compra * 0.05
    console.log("Cliente Normal")
} else {
    console.log("Tipo de cliente no valido")
}

let total = compra - descuento

console.log("Descuento: " + descuento)
console.log("Total a pagar: " + total)