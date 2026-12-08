try:
    def suma():
        numero1= input("Ingresa un numero entero:")
        numero2= input("Ingresa un numero entero:")
        resultado_1= numero1+numero2
        print(resultado_1)
    suma()
    def resta():
        numero1= input("Ingresa un numero entero:")
        numero2= input("Ingresa un numero entero:")
        resultado_2= numero1-numero2
        print(resultado_2)
    resta()
    def divicion():
        numero1= input("Ingresa un numero entero:")
        numero2= input("Ingresa un numero entero:")
        resultado_3= numero1/numero2
        print(resultado_3)
    divicion()
    def multiplicacion():
        numero1= input("Ingresa un numero entero:")
        numero2= input("Ingresa un numero entero:")
        resultado_4= numero1*numero2
        print(resultado_4)
    multiplicacion()
except ValueError:
    print("El dato no es un numero entero")
except ZeroDivisionError:
    print("no se puede dividir en 0")
