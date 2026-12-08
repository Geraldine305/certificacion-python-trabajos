try:
    edad=int(input("Introduce tu edad:"))
    if edad <=3:
        print("eres bebe :3")
    elif edad >=4 and edad <=11:
        print("eres niño/a :3")
    elif edad >=12 and edad <=18:
        print("eres adolecsente :>")
    elif edad >=19 and edad <=29:
        print("eres joven ;)") 
    elif edad >=30 and edad <=40:
        print("eres chavo-ruco :/")
    elif edad >=41 and edad <=100:
        print("eres adulto ;(")
    else:
       print("ESTAS ROBANDO OXIGENO >:(")

except ValueError:
    print("eres menso o que")