#le paso dos listas vacias y devuelvo las listas rellenas
def registrarVotos(lista1,lista2):
    lista1=[]
    lista2=[]
    nombreSindicato = input("Introduce el nombre del sindicato: ").upper()
    lista1.append(nombreSindicato)
    voto = int(input("Introduce un voto: ")) 
    while voto < 0:
        print("valor incorrecto, vuelve a introducir voto mayor que 0")
        voto = int(input("Introduce un voto: ")) 
    lista2.append(voto)
    return[lista1,lista2]


sindicatos = []
votos = []
registro = registrarVotos(sindicatos,votos)
print("Ha sido resgistrado:",registro[0],"con",registro[1],"votos")