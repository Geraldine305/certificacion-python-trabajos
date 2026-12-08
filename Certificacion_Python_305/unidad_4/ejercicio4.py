texto= input("divisor de 12:")
try:
    print(12/ int(texto))
except ValueError:
    print("escribe un entero")
except ZeroDivisionError:
    print("No se puede dividir entre cero 0")
print("finxd")