carrito=[]
n_productos=int(input("Ingresa numero de productos: "))
for i in range(n_productos):
    producto=input("Ingresa el producto a tu carrito; ")
    carrito.append(producto)
print("Lista creada correctamnte")
print(f"Tu carrito contiene{carrito}")
carrito[0]="barritas"
print(f"Tu carrito contiene{carrito}")
