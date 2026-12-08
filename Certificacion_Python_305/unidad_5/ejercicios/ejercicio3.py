import os 
carpeta= os.path.join("catalgo", " reportes")
os.makedirs(carpeta, exist_ok=True)
ruta = os.path.join(carpeta, "mayo.csv")
with open(ruta, "w", encoding="utf-8") as archivo:
    archivo.write("productos, Total\n")

nombre= os.path.basename(ruta)
base, extencion= os.path.splitext(nombre)
print("ruta absoluta", os.path.abspath(ruta))
print("nombre base", base,"|Extencion", extencion)
print("archivo", os.path.isfile(ruta))
print("carpeta", os.path.isdir(ruta))
print("carpeta padre", os.path.isdir(os.path.dirname(ruta)))