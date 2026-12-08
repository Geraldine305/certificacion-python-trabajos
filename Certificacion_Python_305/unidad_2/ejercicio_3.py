colores=["Azul", "Morado","Rojo", "Amarillo", "Verde"]
color=input("Ingresa el color:")
encontrado=False
for contador in colores:
    print(contador)
    # si el color actuales "rojo", detener el bucle
    if contador==color:
        print("color encontrado, saliendo del bucle. . .")
        encontrado=True
        break
if not encontrado:
    print("El color", color, "no se encontro :<")