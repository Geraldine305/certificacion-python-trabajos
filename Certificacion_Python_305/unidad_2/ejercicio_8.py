# realizar un programa que mediante funciones me calcule la venta neta de tres productos , los cuales se recibiran como parametros crear una segunda funcion 
# que reciba como parametro el valor neto de la compra y calcule el iva. crear una trecera funcion que reciba com parametro la venta netta y el iva generado
#y mueestre la ompra ttal 

a= 15
b= 5
c= 20
def productos(a, b, c):
    return a + b + c
total= productos(15,5,20)
def total_neto(productos):
    return productos * 0.16
total_iva=(total_neto)
def compra(total_neto, total_iva):
    return total_iva + total_neto
compra_total=(compra)
print(f"la compra total es: {compra}")
