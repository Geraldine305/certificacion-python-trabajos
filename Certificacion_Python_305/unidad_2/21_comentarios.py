def costo_envio(subtotal):
    #la promocion aplica desde 500
    if subtotal >=500:
        return 0
    return 80
# casos  justos por debajo y  el li,ite
print(costo_envio(499))
print(costo_envio(500))
