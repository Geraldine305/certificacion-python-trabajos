# lista colores =["azuul","rojo"]
matriz=[
    [5,8,1,6],
    [3,9,2,4]
]
# obteniendo la 
filas=len(matriz)
columnoas=len(matriz[0])
for i in range(0,2):
    for j in range(0,3):
        print(f"posicion[{i}][{j}]={matriz[i][j]}")
    