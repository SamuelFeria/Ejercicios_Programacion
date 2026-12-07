def cifradoCesar(texto,n):
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    textoCifrado = ""
    for caracter in texto:
        if caracter in alfabeto:
            posicion = alfabeto.find(caracter) #desvuelve la posicion del caracter dentro de alfabeto
            nuevaPosicion = (posicion + n) % 26 #suma el desplazamiento y vuelve al principio al pasar de la "z". Por ejemplo, la "x" está en la posición 23, y 23 + 3 = 26, que con resto 26 da 0, es decir, la "a".2
            textoCifrado = textoCifrado + alfabeto[nuevaPosicion] 
        else:
            resultado = textoCifrado + caracter
    return textoCifrado

cadena = input("Introduce una frase: ")
num = int(input("Introduce un numero: "))
resultado = cifradoCesar(cadena,num)
print(resultado)