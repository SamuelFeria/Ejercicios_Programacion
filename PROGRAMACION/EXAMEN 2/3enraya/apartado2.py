def colocarFicha(t,ficha, fila, columna):
    t = tablero
    
    colocar = True
    
    if t[fila][columna] == "-":
        tablero[fila][columna]=ficha
    else:
        colocar = False
    return tablero
    
tablero = [["-", "-", "-"], 
           ["-", "-", "-"],
           ["-", "-", "-"]]

fichas = ["X","O"]

resultado = colocarFicha(tablero,fichas[0],0,0)
print(resultado)