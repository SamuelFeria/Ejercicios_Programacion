#paso carta a lista y compruebo si el nombr esta dentro de esa lista si esta, devuelvo la lista y False, si no esta lo añado y devuelvo True.
def daDeAltaRegalo(carta,nombre,regalo,catalogo):
    añadido = True
    nombre = "eva"
    regalo = "puzzle"
    if nombre not in carta:
        carta.append(nombre,regalo)
    else:
        añadido = False
        
    return [carta,añadido]



carta = "ana:bici;luis:balon;marta:bici;omar:libro"
catalogo ="bici,balon,puzle,libro,patines,consola"
grupo = ["ana","marta","eva"]


"""assert daDeAltaRegalo(carta,"eva","puzzle",catalogo)==("ana:bici;luis:balon;marta:bici;omar:libro")
assert daDeAltaRegalo(carta,"eva","dron",catalogo)==(carta,False)
assert daDeAltaRegalo(carta,"eva","bal",catalogo) == (carta,False)
assert daDeAltaRegalo("","eva","patines",catalogo)== ("eva:patines",True)
print("Todas las pruebas correctas")"""