def getProducto(ventas,nombreProducto):
    encontrado = False
    i = 0
    fila = []
    while encontrado == False and i < len(ventas):
        if nombreProducto == ventas[i][0]:
            encontrado = True
            fila = ventas[i]
        
        i = i + 1
    return fila           
    
def calcularIngresos(ventas,nombreProducto):
    fila = getProducto(ventas,nombreProducto)
    
    resultado = fila[1] * fila[2]
    return resultado
    
    
    
        

producto = input("Introduce el nombre del producto: ")
ventas = [
    ["Portátil", 150, 799.99, 4.5],
    ["Smartphone", 250, 599.99, 4.3],
    ["Auriculares", 400, 49.99, 4.0],
    ["Tablet", 120, 299.99, 3.9],
    ["Monitor", 180, 199.99, 4.2],
    ["Smartwatch", 220, 149.99, 4.1],
    ["Teclado mecánico", 300, 89.99, 4.4],
    ["Ratón gaming", 350, 59.99, 4.0],
    ["Cámara digital", 90, 999.99, 4.6],
    ["Consola", 200, 399.99, 4.7]
]
#fila_completa = getProducto(ventas,producto)
resultado = calcularIngresos(ventas,producto)
#print(fila_completa)
print(resultado)