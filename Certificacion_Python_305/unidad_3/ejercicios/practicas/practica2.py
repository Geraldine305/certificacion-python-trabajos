import sys
if len (sys.argv) != 3:
    sys.exit("Uso: python raiz.py NUMERO")
numero= float(sys.argv[1])
numero2= float(sys.argv[2])
resultado= numero+numero2
print(f"La suma de {numero} + {numero2} es {resultado}")