salario_base = float(input("Ingrese el salario base: "))
horas_extra = float(input("Ingrese las horas extra trabajadas: "))
valor_hora = float(input("Ingrese el valor por hora: "))

pago_extra = horas_extra * (valor_hora * 1.5)

salario_total = salario_base + pago_extra

print("El salario total es:", salario_total)