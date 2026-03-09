print("Calculadora simple")

num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))

print("Operaciones disponibles:")
print("1 - Sumar")
print("2 - Restar")
print("3 - Multiplicar")
print("4 - Dividir")

op = input("Elige una operación (1/2/3/4): ")

if op == "1":
    resultado = num1 + num2
    print("Resultado:", resultado)

elif op == "2":
    resultado = num1 - num2
    print("Resultado:", resultado)

elif op == "3":
    resultado = num1 * num2
    print("Resultado:", resultado)

elif op == "4":
    if num2 != 0:
        resultado = num1 / num2
        print("Resultado:", resultado)
    else:
        print("No se puede dividir por 0")

else:
    print("Operación inválida")