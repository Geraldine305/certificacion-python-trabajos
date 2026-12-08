#cadenas y concatemacion
cadena1='Hola '
cadena2="Mundo "
multilinea="""Esto es una cadena 
de varias lineas"""
print(cadena1 + cadena2 + multilinea)
#repeticion
eco="ja"*3
print(eco)
# cambiar una cadena de mayusculas a miusculas
tu_nombre='Estrella'
print(tu_nombre.upper())
print(tu_nombre.lower())
# rempazar texto en una cdena
frase="me gusta programacion"
print(frase.replace("programacion","lengua y comunicacion"))
# formato de cadenas
edad=17
nombre='Estrella'
mensaje=f"Hola, me llamo {nombre} y tengo\n{edad}años"
print(mensaje)
#contar caractere
texto= "¡Felicidades por seguir en el cecy!!!" 
cantidas_caracteres=len(texto)
print(cantidas_caracteres)
#comprobar si un  textto tiene una palaba
oracion="aprender java es divertido"
if "java" in oracion:
    print("encontrado")
else:
    print("no hay xD")
# validada contenido de una cadena
ncadena="hkvih"
print(ncadena.isalpha())
print(ncadena.isdigit())