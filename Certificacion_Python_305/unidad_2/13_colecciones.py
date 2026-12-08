# creando un diccionario e ptyhon 
persona={
    "nombre": "sofia",
    "edad": 28,
    "profesion": "ingeneria",
    "estudiante":False 
}
print(persona)
print(persona["profesion"])
#se puede hacer y usar elmetodoget .get()
#es util que no teda error sila clave no existe
print(persona.get("edad"))
# mo dificar un valor existente 
persona["edad"]=29
print(persona.get("edad"))
#GREFR PAR O CLAVE 
persona["cuidad"]="san pepe ranch"
print(persona)
# recorrrerun diciionario co un bucle 
for clave,valor in persona.items():
    print(f"{clave}:{valor}")