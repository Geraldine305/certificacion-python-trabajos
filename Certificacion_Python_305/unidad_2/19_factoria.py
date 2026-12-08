def factorial(numero):
    if numero < 0:
        raise ValueError("El numero no puede ser negativo")
    elif numero==0:
        return 1
    else:
       return numero*factorial(numero)
factorial(-3)
print(factorial(1))
print(factorial(1))
