for texto in ("12", "doce"):
    print(f"Entrar: {texto}")
    try:
        numero = int(texto)
        print(f"convertido: {numero}")
    except ValueError:
        print("No se puede convertir")
    print("fin del intento ")