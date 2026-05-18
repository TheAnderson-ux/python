def suma_recursiva(valor, lista):
    
    if len(lista) == 0:
        return 0


    primero = lista[0]

  
    if primero >= valor:
        return primero + suma_recursiva(valor, lista[1:])
    else:
        return suma_recursiva(valor, lista[1:])


numeros = [2, 8, 5, 1, 9, 4]
valor = 5

resultado = suma_recursiva(valor, numeros)
print("La suma es:", resultado)