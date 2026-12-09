def cuentaRegalo(carta,personas,regalo):
    nombres = ["ana","luis","marta","omar"]
    numPersonas = 0
    for valor in carta:
        if valor == nombres:
            numPersonas = numPersonas + 1
    return numPersonas


carta = "ana:bici;luis:balon;marta:bici;omar:libro"
catalogo ="bici,balon,puzle,libro,patines,consola"
grupo = ["ana","marta","eva"]
salida = cuentaRegalo(carta,catalogo,grupo)
print(salida)


assert cuentaRegalo(carta, grupo, "luis") == 2
assert cuentaRegalo(carta, grupo, "omar") == 0
assert cuentaRegalo(carta,["omar, luis"], "libro") == 1
assert cuentaRegalo(carta,[], "bici") == 0
print("Todas las pruebas correctas")