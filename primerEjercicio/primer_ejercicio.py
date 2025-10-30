def invertir_array(mi_array):
    array_invertido = []
    for i in range(len(mi_array) - 1, -1, -1):
        array_invertido.append(mi_array[i])
    return array_invertido
cantidad = int(input("Ingrese la cantidad de elementos del array: "))
mi_array = []
for _ in range(cantidad):
    elemento = input("Ingrese un elemento para el array: ")
    mi_array.append(elemento)
    
print(f"Tu array original es: {mi_array}")
array_resultado = invertir_array(mi_array)
print(f"Tu array invertido es: {array_resultado}")