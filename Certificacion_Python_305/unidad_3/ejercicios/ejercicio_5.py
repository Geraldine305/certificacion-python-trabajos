# ejemplo on x crear un arhivo nuevo
# si el archivo ya exixste se general un error 
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("hole :3")
        archivo.write("gato :3\n")
        print("Archivo creado")
except FileExistsError:
    print("El archivo ya exixte")