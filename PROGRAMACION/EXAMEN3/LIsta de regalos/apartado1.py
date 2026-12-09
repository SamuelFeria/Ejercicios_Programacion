def buscaRegalo(carta,nombre):
    grupo1 = carta.split(";")
    regalo = ""
    i = 0
    #recorro la lista, busco el nombre de luis y me quedo con la parte despues de los dos puntos y la guardo en regalo, luego devuelvo regalo.
    while nombre != grupo and i < len(grupo1):
        if nombre == "luis:balon":
            regalo = grupo1[i:i]
        else:
            i = i+1
    return regalo
        

nombre = "luis"
carta = "ana:bici;luis:balon;marta:bici;omar:libro"
catalogo ="bici,balon,puzle,libro,patines,consola"
grupo = ["ana","marta","eva"]

resultado = buscaRegalo(carta,nombre)
print(resultado)

assert buscaRegalo(carta, "luis") == "balon"
assert buscaRegalo(carta, "omar") == "libro"
assert buscaRegalo(carta, "eva") == "No está en la lista"
assert buscaRegalo("", "ana") == "No está en la lista"
print("Todas las pruebas correctas")
