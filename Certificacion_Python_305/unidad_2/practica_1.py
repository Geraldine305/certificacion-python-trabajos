alumnos=[]
calificacion=[]
cantidad= int(input("¿cuantos alumnos vas a registrar?"))
cantidad=int(input("¿cual sera su calificacion?"))

for contador in range(cantidad):
    producto=input(f"ingresa el nombre del alumo{contador+1}:")
    producto2=input(f"ingresa la calificacion del alumno {contador+1}:")
    alumnos.append(producto)
    alumnos.append(producto2)


print("\nTu caificacion por fila es :")
print(alumnos)