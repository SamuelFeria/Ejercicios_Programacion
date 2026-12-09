#recibo un recurso y le añado los permisos a ese fichero, comparandolos de la lista segun si es permisos[0]o[1]o[2]
def calculaPermisosATexto(fila):
    cadena =""
    
    for i in range(len(fila)):
       cadena = cadena +fila[i] 
    return cadena
#recibo lista de permisos y recursos y cuando se el primer valor de la lista imprimo por valores
def ejecutaLs(permisos,recursos):
    listadoPermisos = ""
    for i in range(len(permisos)):
        for j in range (len(recursos)):
            listadoPermisos = str(recursos[j])+" "+str(permisos[i])
           
    return listadoPermisos
    

#directorio = input("Introduce el nombre del fichero: ")
recursos = ["informe.txt","web","backup"]
permisos = [["r","w","-"],
            ["r","w","x"],
            ["r","-","-"]]
print(calculaPermisosATexto(permisos[0]))
print(calculaPermisosATexto(permisos[1]))
print(calculaPermisosATexto(["-","-","-"]))
resultado = ejecutaLs(recursos,permisos)
print(resultado)