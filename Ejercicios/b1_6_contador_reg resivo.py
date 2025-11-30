num = input("Ingrese un número entero positivo:")
num = int(num)
if num > 0:
    def contador_regresivo(n):
        if n == 0:
            print("¡Despegue!")
        else:
            print(n)
            contador_regresivo(n - 1)
    contador_regresivo(num)
else:
    print("Por favor, ingrese un número entero positivo.")

