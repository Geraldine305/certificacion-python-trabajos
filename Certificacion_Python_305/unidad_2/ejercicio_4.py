promedio=[8,9,10,5,6]
promedio_bajo=promedio[0]
promedio_alto=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador 
    if contador>promedio_alto:
            promedio_alto=contador 
print(promedio_alto)
print(promedio_bajo)