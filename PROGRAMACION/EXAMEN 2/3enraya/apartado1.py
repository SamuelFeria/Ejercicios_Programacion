#creo matrices y las devuelvo
def crear_tablero():
    lista = []
    lista2 = []
    lista3=[]
    for i in range (0,3):
       lista.append(" ")
    for i in range (0,3):
        lista2.append(" ")
    for i in range (0,3):
        lista3.append(" ")
    return [lista,lista2,lista3]
    
def mostrar_tablero(t):
    for i in range(len(t)):
        fila = t[i]
        for j in range(len(fila)):
            columna = fila[j]
        
    return [fila, columna]
    
t = crear_tablero()
tablero = mostrar_tablero(t)
print(t) 
print(tablero)

gana_por_fila = [["X", "X", "X"]], [["-", "O", "-"]], [["-", "-", "O"]]
gana_por_columna = [["X", "O", "-"]], [["X", "O", "-"]], [["X", "-", "-"]]