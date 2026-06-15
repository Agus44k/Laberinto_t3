laberinto = [
    ['F', 1,  1,  1,  0, 1, 1,  1, 1],
    [-2,  0,  0, -1,  0, 1, 0,  1, 0],
    [1,  1,  0,  1,  1, 1, 0,  1, 0],
    [0,  1,  0, -1,  0, 0, 0, -1, 0],
    [1,  1,  1,  1,  1, 1, 1,  1, 0],
    [-1,  0,  0,  0,  0, 0, 0,  1, 1],
    [1,  1,  1,  1, -1, 1, 1,  1, 0],
    [1,  0,  0,  1,  0, 1, 0,  1, 0],
    ['I', 1, -1,  1,  1, 1, 0,  1, 1]
]

solucion = []
for i in range(9):
    solucion.append([0, 0, 0, 0, 0, 0, 0, 0, 0])

visitado = []
for i in range(9):
    visitado.append([False, False, False, False,
                    False, False, False, False, False])


def imprimir(matriz):
    for fila in matriz:
        print(fila)
    print("")


def valido(f, c, vidas):
    if f < 0 or f > 8 or c < 0 or c > 8:
        return False

    if laberinto[f][c] == 0:
        return False

    if visitado[f][c] == True:
        return False

    casilla = laberinto[f][c]
    v = vidas

    if casilla == -1:
        v = v - 1
    if casilla == -2:
        v = v - 2

    if v <= 0:
        return False

    return True


def resolver(f, c, vidas):
    if f == 0 and c == 0:
        solucion[f][c] = 1
        imprimir(solucion)
        return True

    if valido(f, c, vidas) == True:
        visitado[f][c] = True
        solucion[f][c] = 1
        imprimir(solucion)

        casilla = laberinto[f][c]
        if casilla == -1:
            vidas = vidas - 1
        if casilla == -2:
            vidas = vidas - 2

        if resolver(f + 1, c, vidas) == True:
            return True
        if resolver(f, c + 1, vidas) == True:
            return True
        if resolver(f - 1, c, vidas) == True:
            return True
        if resolver(f, c - 1, vidas) == True:
            return True

        visitado[f][c] = False
        solucion[f][c] = 0
        imprimir(solucion)
        return False

    return False


print("laberinto")
imprimir(laberinto)

print("buscando salida")

if resolver(8, 0, 3) == True:
    print("el raton ha salido del laberinto")
    imprimir(solucion)
else:
    print("no salio")
