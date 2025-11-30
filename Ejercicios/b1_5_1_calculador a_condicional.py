num1 = input("Ingrese el primer número: ")
num2 = input("Ingrese el segundo número: ")
operacion = input("Ingrese la operación que desea realizar (+, -, *, /): ")
if operacion == "+":
    resultado = float(num1) + float(num2)
    print("El resultado de la suma es: " + str(resultado))
elif operacion == "-":
    resultado = float(num1) - float(num2)
    print("El resultado de la resta es: " + str(resultado))
elif operacion == "*":
    resultado = float(num1) * float(num2)
    print("El resultado de la multiplicación es: " + str(resultado))
elif operacion == "/":
    if float(num2) != 0:
        resultado = float(num1) / float(num2)
        print("El resultado de la división es: " + str(resultado))
    else:
        print("Error: No se puede dividir por cero.")
else:
    print("Operación no válida. Por favor, ingrese una de las siguientes operaciones: +, -, *, /.")
