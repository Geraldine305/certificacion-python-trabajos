def convertir(texto):
    try:
        return int(texto)
    finally:
        print("fin de la convercion")

print(convertir("8"))
try:
    convertir("ocho")
except ValueError:
    print("el codigo que llamo detecto el erro")