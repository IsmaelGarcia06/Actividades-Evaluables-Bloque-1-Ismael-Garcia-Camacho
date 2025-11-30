num1 = input("ingrese un número para ver su tabla de multiplicar: ")
num1 = int(num1)
for i in range(1, 11):
    resultado = num1 * i
    print(f"{num1} x {i} = {resultado}")