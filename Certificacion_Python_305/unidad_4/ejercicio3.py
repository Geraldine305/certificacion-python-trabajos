texto=input("Cuanto boletos nesecitas:")
try:
    cantidad=int(texto)
    print(f"boletos solisitados:{cantidad}")
except ValueError:
    print(f"Escribe un numero entero")
print("Fin del registro")    