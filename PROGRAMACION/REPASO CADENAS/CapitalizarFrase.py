def capitalizarFrase(frase):
    palabras = frase.split()
    primeraMayuscula = ""
   
    for palabra in palabras:
        letra = palabra[0].upper()
        primeraMayuscula= primeraMayuscula +  letra + palabra[1:] + " "
    return primeraMayuscula

texto = input("Introduce una frase: ")
resultado = capitalizarFrase(texto)
print(resultado)