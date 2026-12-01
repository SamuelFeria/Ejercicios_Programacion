def crearMatriz(numero):
    lista = []
    i=1
    while len(lista) < numero:
        lista.append(i)
        i = i+1
    return lista


def crearTabla(n):
    lista = crearMatriz(n)
    resultado = []
    for i in lista:
        while len(resultado)< len(lista):
            resultado.append(i*n)
            lista.append(resultado)
    return resultado
#terminar        
            
        
num = int(input("Introduce un número: "))
resultadoLista = crearMatriz(num)
print(resultadoLista)
resultadoTabla = crearTabla(num)
print(resultadoTabla)