"""Eliminar un borrador y avisar si el archivo no exixte """
import os  #permite eliminar un archivo con os.remove 
try:
    #buscar el archivo en la carpeta de trabajo e intetnatr eliminar
    os.remove("asistentes.txt")
except FileExistsError :
    #si pytho no encuentra el archvo mustra el aviso
    print("Archivo ya no exite")
