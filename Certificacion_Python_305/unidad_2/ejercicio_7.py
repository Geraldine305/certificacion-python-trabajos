mapa=[
    [".",".",".","."],
    [".","Y",".","."],
    [".",".",".","X"],
    [".",".",".","."]
]
filas=len(mapa)
columnas=len(mapa[0])
for i in range(filas):
    for j in range(columnas):
        if mapa[i][j]=="X":
            print(f"tesoro encontrado en la pocicion:[{i}],[{j}]")
        if mapa[i][j]=="Y":
            print(f"tesoro encontrado en la pocicion:[{i}],[{j}]")