import io
with io.StringIO() as registro:
    registro.write("ana\n")
    registro.write("luis\n")
    registro.seek(0)
    contenido = registro
with io.open("asistencia_io.txt", "w", encoding="utf-8")as archivo:
    archivo.write(contenido)
    print(contenido, end="")