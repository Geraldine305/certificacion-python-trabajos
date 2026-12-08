try:
    numero1=float(input("ingresa el primer numero:"))
    numero2=float(input("ingresa el segundo numero:"))
    resultado=numero1/numero2

except ZeroDivisionError: 
    print("DIVICION ENTRE CERO ES IMPOSIBLE")
except ValueError:
    print("SOLO SE PUEDEN NUMEROS")
else:
    print("el resultado es:", resultado)
finally:
    print("PROGRAMA FINALIZADO")