def esPalindromo(cadena):
    limpia = ""
    for caracter in cadena.lower():
        if caracter != " ":
            limpia = limpia + caracter
    invertida = ""
    for caracter in limpia:
        invertida = caracter + invertida
    return limpia == invertida

assert esPalindromo("Anita lava la tina") == True
assert esPalindromo("reconocer") == True
assert esPalindromo("python") == False
assert esPalindromo("") == True
print("Todas las pruebas correctas")

texto = input("Introduce una cadena: ")
if esPalindromo(texto):
    print("Es un palíndromo")
else:
    print("No es un palíndromo")