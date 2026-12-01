def pasarDecimalABinario(num):
    num = numero
    binario = []
    cociente = num
    while cociente > 0:
        resto = num //2
        binario.append(resto)
        cociente = num % 2
    return (binario)

numero = int(input("Introduce un número: "))
resultado = pasarDecimalABinario(numero)
print(resultado)