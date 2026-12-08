#realizar un  programa con 4 funciones (suma, resta, multiplicacion y division). deberos d realizar una prueba por cada funcion con dos numeros

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b == 0:
        return "Error: no se puede dividir entre cero"
    return a / b


# Pruebas con dos números por cada función
print("Suma (10 + 5):", sumar(10, 5))
print("Resta (10 - 5):", restar(10, 5))
print("Multiplicación (10 * 5):", multiplicar(10, 5))
print("División (10 / 5):", dividir(10, 5))
