def contarVocales(cadena):
    vocales= 0
    for i in cadena:
    
        if i == "a" or i == "e" or i == "i" or i == "o" or i == "u":
            vocales = vocales + 1
    return vocales

texto = input("Intrododuce una cadena: ").lower()
vocales = contarVocales(texto)
print(vocales)