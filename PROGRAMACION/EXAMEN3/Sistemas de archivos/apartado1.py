#inicializo menu y se repite hasta que escriba exit, si se escribe otro comando tiene que poner no reconocido.
def mostarMenu():
    print("===GESTION DE PERMISOS===")
    print("Escribe [ls] si deseas registrar votos: ")
    print("Escribe [num] si deseas ver el sindicato mas votado: ")
    print("Escribe [chmod] si deseas ver resultados agrupados: ")
    print("Introduce exit si deseas salir: ")
    menu = input("Introduce la palabra a la que deseeas acceder: ").lower()
    while menu !="exit":  
        match menu:
            case "ls":
                print("Listando permisos")
                    
            case "num":
                print("Calculando el valor númerico")
                
            case "chmod":
                print("Cambiando persmisos")
        
            case _:
                print("Comando no reconocido")
                
        print("===GESTION DE PERMISOS===")
        print("Escribe [ls] si deseas registrar votos: ")
        print("Escribe [num] si deseas ver el sindicato mas votado: ")
        print("Escribe [chmod] si deseas ver resultados agrupados: ")
        print("Introduce exit si deseas salir: ")
        menu = input("Introduce la palabra a la que deseeas acceder: ").lower()
    print("Fin del programa")
    
resultado = mostarMenu()
