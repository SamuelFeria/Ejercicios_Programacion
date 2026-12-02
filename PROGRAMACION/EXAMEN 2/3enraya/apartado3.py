def filaCompleta(t,fila):
    tablero1 = tablero
    gana = True
    for i in tablero:
        if  tablero[0] == "X" and tablero[1] == "X" and tablero[2] == "X":
            gana == True
        else:
            gana == False
    return gana


tablero = [["X", "X", "X"], 
           ["-", "-", "-"],
           ["-", "-", "-"]]
resultado = filaCompleta(tablero,[0])
print(resultado)