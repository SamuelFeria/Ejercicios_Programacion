def pedirExpediente():
    expediente = []
    nombre = input("Introduce el nombre del alumno: ")
    expediente.append(nombre)
    for i in range(3):
        nota = input("Introduce la nota del parcial: ")
        expediente.append(nota)
    return expediente

def mostrarMenu():
    print("==============================")
    print("[CENTRO EDUCATIVO]")
    print("==============================")
    print("Elige una opción: ")
    print(" [A]")
    print(" [B]")
    print(" [C]")
    print(" [D]")
    print("[Salir], si deseas salir del menú")
    opcion = input("Introduce un grupo: [A], [B], [C] o [D] ").upper()
    numAlumnos=0
    while opcion != "SALIR":
        match opcion:
            case "A":
                print("Has elegido el grupo A")
                numAlumnos = 25
            case "B":    
                print("Has elegido el grupo B")
                numAlumnos = 28
            case "C":
                print("Has elegido el grupo C")
                numAlumnos = 31
            case "D":
                print("Has elegido el grupo D")
                numAlumnos = 29
                
        for i in range(numAlumnos):
            pedirExpediente()    
        print("==============================")
        print("[CENTRO EDUCATIVO]")
        print("==============================")
        print("Elige una opción: ")
        print(" [A]")
        print(" [B]")
        print(" [C]")
        print(" [D]")
        print("[Salir], si deseas salir del menú")
        opcion = input("Introduce un grupo: [A], [B], [C] o [D] ").upper()

print("Fin del programa")
        

resultado = mostrarMenu()
print(resultado)