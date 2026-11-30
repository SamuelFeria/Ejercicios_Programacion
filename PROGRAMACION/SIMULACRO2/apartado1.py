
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

salida = inicializaMenu()
