let n1 = parseInt(prompt("Ingrese el primer numero"))
let n2 = parseInt(prompt("Ingrese el segundo numero"))
let n3 = parseInt(prompt("Ingrese el tercer numero"))

let numeros = [n1, n2, n3]

numeros.sort(function(a, b) {
    return a - b
})

console.log("Numeros en orden ascendente:")
console.log(numeros)