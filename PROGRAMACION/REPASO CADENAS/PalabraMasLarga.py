def palabraMasLarga(frase):
    palabras = frase.split()
    masLarga = palabras[0]
    for palabra in palabras:
        if len(palabra) > len(masLarga):
            masLarga = palabra        
    return masLarga

texto = input("Introduce una frase: ")
resultado = palabraMasLarga(texto)
print(resultado)