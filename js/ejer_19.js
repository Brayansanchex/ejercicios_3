salario= 2500000
if( salario < 2000000)
{
salario = salario + (salario * 0.0)
console.log("El nuevo salario es:"+ salario)
}
else if (salario <3000000)
{
salario = salario + (salario * 0.10)
console.log("El nuevo salario es:"+ salario)
}
else if (salario > 3000000)
{
salario = salario + (salario * 0.20)
console.log("El nuevo salario es:"+ salario)
}
else {
console.log("El salario no se ha modificado")
}