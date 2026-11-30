#recibo la fase y la puntuacion de los equipos y devuelvo los clasificados
def calculaClasificados(fase,puntuacion):
    fase = elegirFase()
    puntuacion = registrarPuntuaciones(fase)
    while fase != "I" or fase != "S" or fase != "F":
            puntuacion = registrarPuntuaciones(fase)
            if fase == "I":
                print("Fase inicial")
            elif fase == "S":
                print("Fase semifinal")
            elif fase == "F":
                print("Fase final")
            else:
                print("La Fase", fase ,"no ha sido registrada en el sistema")
    
#recibo la fase y la puntuacion de los equipos.
def listarPuntuacionesEquipo(fase,puntuacion):
    fase = elegirFase()
    while fase != "I" or fase != "S" or fase != "F":
        puntuacion = registrarPuntuaciones(fase)
        if fase == "I":
            print("Fase inicial")
        elif fase == "S":
            print("Fase semifinal")
        elif fase == "F":
            print("Fase final")
        else:
            print("La Fase", fase ,"no ha sido registrada en el sistema")

#pedimos al usuario que introduzca los datos de los equipos, recibimos la fase en la que estamos y devolvemos 3 listas
def registrarPuntuaciones(fase):
    fase = elegirFase()
    listaInicial = []
    listaSemifinal=[]
    listaFinal=[]
    while fase != "I" or fase != "S" or fase != "F":
        if fase == "I":
            print("Estas en la fase inicial, agrega el nombre de los equipos: ")
            while len(listaInicial) < 8:
                nombre = input("Introduce el nombre del equipo seguido de dos puntos y su puntuacion: ")
                listaInicial.append(nombre)
                listaInicial.split(":")
            print(listaInicial)
        elif fase == "S":
            print("Estas en la semifinal, agrega el nombre de los equipos: ")
            while len(listaSemifinal) < 4:
                nombre = input("Introduce el nombre del equipo seguido de dos puntos y su puntuacion: ")
                listaSemifinal.append(nombre)
                listaSemifinal.split(":")
            print(listaSemifinal)
        elif fase == "F":
            print("Estas en la final, agrega los nombres del equio: ")
            while len(listaFinal) < 2:
                nombre = input("Introduce el nombre del equipo seguido de dos puntos y su puntuacion: ")
                listaFinal.append(nombre)
                listaFinal.split(":")
            print(listaFinal)
        return[listaInicial,listaSemifinal,listaFinal]

#validamos un menu para elegir en la fase que estamosy devolvemos la fase
def elegirFase():
    print("====MENU===")
    print("Pulsa [I] si quieres registrar en la fase inicial: ")
    print("Pulsa [S] si quieres registrar en la semifinal: ")
    print("Pulsa [F] si quieres registrar en la final: ")
    print("Pulsa [Z] si deseas salir: ")
    fase = input("¿A qué fase deseas acceder?: ").upper() 
    
    while fase != "Z":
        match fase:
                case "I":
                    print(" Estas en la fase inicial")
                    registro = registrarPuntuaciones(fase)
                case "S":
                    print("Estas en la semifinal")
                    registro = registrarPuntuaciones(fase)
                case "F":
                    print("Estas en la final")
                    registro = registrarPuntuaciones(fase)
                case _:
                    print("Opcion incorrecta")
                    
        print("====MENU===")
        print("Pulsa [I] si quieres registrar en la fase inicial: ")
        print("Pulsa [S] si quieres registrar en la semifinal: ")
        print("Pulsa [F] si quieres registrar en la final: ")
        print("Pulsa [Z] si deseas salir: ")
        fase = input("¿A qué fase deseas acceder?: ").upper()
    print("FIN")
    return fase
     
#inicializo menu
def inicializaMenu():
    print("====MENU===")
    print("Pulsa [R] si deseas registrar puntuaciones: ")
    print("Pulsa [L] si deseas ver lista de equipos y puntuaciones: ")
    print("Pulsa [C] si deseas ver la lista de clasificados: ")
    print("Pulsa [S] si deseas salir: ")
    menu = input("Introduce una letra para acceder al menu: ").upper()
    while menu != "S":
        match menu:
                case "R":
                    fase = elegirFase()
                                
                    print()
                        
                case "L":
                    
                    print()
                    
                case "C":
                    
                    print()
                    
                case _:
                    print("Opcion Incorrecta")
                    
        print("====MENU===")
        print("Pulsa [R] si deseas registrar puntuaciones: ")
        print("Pulsa [L] si deseas ver lista de equipos y puntuaciones: ")
        print("Pulsa [C] si deseas ver la lista de clasificados: ")
        print("Pulsa [S] si deseas salir: ")
        menu = input("Introduce una letra para acceder al menu: ").upper()
    print("FIN")
empezar = inicializaMenu()




