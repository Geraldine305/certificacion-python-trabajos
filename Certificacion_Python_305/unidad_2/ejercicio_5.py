carrito=[]
cantidad= int(input("¿cuantos productos quierez agregaal carrito?"))
for contador in range(cantidad):
    producto=input(f"ingresa el producto{contador+1}:")
    carrito.append(producto)
print("\nTu lista de compra es:")
print(carrito)