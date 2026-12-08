# ciclo externo para el numero de la base de la tabla 
for i in range(1,4):
    print(f"---Tabla de {i}")
    # ciclo interno paa multiplicar del 1 al 10
    for j in range(1,11):
        #1(i)*1(j)=1
        print(f"{i} X {j} = {i*j}")
    print(f"Aqui acaba la tabla del {i}")