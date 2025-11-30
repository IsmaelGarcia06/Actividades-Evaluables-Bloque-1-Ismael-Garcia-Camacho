def sumar (a,b):
    print(a+b)
    sumar(7, 3)
def saludo(nombre, saludo="Hola"):
    print(f"{saludo}, {nombre}!")
    saludo("Carlos")
    saludo("Ana", "Buenos días")

#registro_usuario
def registro_usuario (nombre, edad, ciudad="Madrid"):
    print(f"Usuario {nombre} de {edad} años registrado con éxito.")
    registro_usuario("Luis", 25, "Barcelona")
    registro_usuario("Marta", 30)

#calculadora

def sumar(a, b):
    return a + b
def restar(a, b):
    return a - b
def multiplicar(a, b):
    return a * b
def dividir(a, b):
    if b == 0:
        return "Error: División por cero no permitida."
    return a / b
def calculadora(num1, num2, operacion):
    match operacion:
        case "+":
            return sumar(num1, num2)
        case "-":
            return restar(num1, num2)
        case "*":
            return multiplicar(num1, num2)
        case "/":
            return dividir(num1, num2)
        case _:
            return "Operación no válida. Use +, -, *, /."
print(calculadora(10, 5, "+"))
print(calculadora(10, 5, "-"))
print(calculadora(10, 5, "*"))
print(calculadora(10, 0, "/"))
print(calculadora(10, 5, "/"))
print(calculadora(10, 5, "^"))
