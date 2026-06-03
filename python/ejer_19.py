salario= 2500000
if (salario < 20000000):
      salario_final = salario - (salario * 0.0)
      print("El salario final es: ", salario_final)
elif (salario <= 3000000):
      salario_final = salario - (salario * 0.10)
      print("El salario final es: ", salario_final)
elif (salario >= 3000000):    
      salario_final = salario - (salario * 0.20)
      print("El salario final es: ", salario_final)
else:   
      print("El salario es incorrecto")
