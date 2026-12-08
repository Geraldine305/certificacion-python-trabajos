# lo mismoque nombre sera numero de control elsegunfo dera nombre y nombrey semestre de dos alumnos 

def crear_perfil(numero_control,**datos):
    return{"Numero de control":numero_control,**datos}
perfil=crear_perfil("0060", nombre="estrella", carrera="programacion", semestre="3")
print(perfil["Numero de control"],perfil["nombre"],perfil["carrera"],perfil["semestre"])

perfil=crear_perfil("2541", nombre="Dulce", carrera="programacion", semestre="3")
print(perfil["Numero de control"],perfil["nombre"],perfil["carrera"],perfil["semestre"])