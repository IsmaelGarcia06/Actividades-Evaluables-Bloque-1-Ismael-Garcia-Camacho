num1 = input("Ingrese el primer número: ")
num2 = input("Ingrese el segundo número: ")
operacion = input("Ingrese la operación que desea realizar (+, -, *, /): ")
match operacion:
    case "+":
        resultado = float(num1) + float(num2)
        print("El resultado de la suma es: " + str(resultado))
    case "-":
        resultado = float(num1) - float(num2)
        print("El resultado de la resta es: " + str(resultado))
    case "*":
        resultado = float(num1) * float(num2)
        print("El resultado de la multiplicación es: " + str(resultado))
    case "/":
        if float(num2) != 0:
            resultado = float(num1) / float(num2)
            print("El resultado de la división es: " + str(resultado))
        else:
            print("Error: No se puede dividir por cero.")
    case _:
        print("Operación no válida. Por favor, ingrese una de las siguientes operaciones: +, -, *, /.")
