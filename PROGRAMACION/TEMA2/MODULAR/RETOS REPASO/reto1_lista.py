def pintarMenu(opcion):
    print("====Menu====")
    print("Pulsa [A] para añadir canción: ")
    print("Pulsa [B] para ver la duraciñon de la canción: ")
    print("Pulsa [C] para ¿?: ")
    print("Pulsa [Z] para salir: ")

def anhadirCacion(titulo,segundos):
     listaTitulos =[]
     listaDuraciones = []
     titulo = input("Introduce el titulo de una cancion: ")
     listaTitulos.append(titulo)
     segundos = int(input("Intoruce la duración de la cación(segundos):"))
     listaDuraciones.apped(segundos)
     return [listaTitulos,listaDuraciones]

     
opcion=""
menu = pintarMenu(opcion)
print(menu)
opcion = input("Introduce una opcion: ").upper()

listaTitulos = []
listaDuraciones = []
while opcion != "Z":
    match opcion:
            case "A":
                anhadir = anhadirCancion(titulo,segundos)
                print()
            case "B":
              print()
            case "C":
              print()
            case _:
                print("Opcion Incorrecta")
    print(menu)
    opcion = input("Introduce una opcion: ").upper()