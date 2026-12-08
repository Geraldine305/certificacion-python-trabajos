def repartir(total, texto):
    try:
        return total/ int(texto)
    except ValueError as error:
        print(f"escribe un enterro ({error})")
    except ZeroDivisionError:
        print("DEBE HABER AL MENOS DE UNA PERSONA")
    return None

for entrada in ("4", "CERO", "0"):
    print(repartir(12, entrada))