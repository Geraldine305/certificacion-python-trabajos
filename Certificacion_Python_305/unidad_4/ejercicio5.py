"""PROGRAMA QUE CALCULA EL DOBLE DE UN NUMERO ENTERO"""
texto= input("numero entero:")
try:
    numero= int(texto)
except ValueError:
    print("El dato no es un entero -_-")
else:
    print(f"el doble es {numero*2}")