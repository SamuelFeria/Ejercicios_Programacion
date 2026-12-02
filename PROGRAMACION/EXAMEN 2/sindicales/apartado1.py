#inicializo menu
def mostarMenu():
    print("===ELECCIONES SINDICALES===")
    print("Pulsa [1] si deseas registrar votos: ")
    print("Pulsa [2] si deseas ver el sindicato mas votado: ")
    print("Pulsa [3] si deseas ver resultados agrupados: ")
    print("Introduce nº negativo si deseas salir: ")
    menu = int(input("Introduce una número para acceder al menú: "))
    while menu >0:  
        match menu:
            case 1:
                print("Registrando")
                    
            case 2:
                print("Calculando el más votado")
                
            case 3:
                print("Presentando resultados agrupados")
        
            case _:
                print("Opcion Incorrecta")
                
        print("===ELECCIONES SINDICALES===")
        print("Pulsa [1] si deseas registrar votos: ")
        print("Pulsa [2] si deseas ver el sindicato mas votado: ")
        print("Pulsa [3] si deseas ver resultados agrupados: ")
        print("Introduce nº negativo si deseas salir: ")
        menu = int(input("Introduce una número para acceder al menú: "))
    print("Fin del programa")
    
resultado = mostarMenu()




                    
        