# segun la fila busco miro los permisos y los sumo
def calculaValorNumericoChmod(fila):
    r = 4
    w = 2
    x = 1
    suma = 0
    for i in range(len(fila)):
        fila [i] = suma + r + w
           
    return suma
recursos = ["informe.txt","web","backup"]
permisos = [["r","w","-"],
            ["r","w","x"],
            ["r","-","-"]]
print(calculaValorNumericoChmod(permisos[0]))

