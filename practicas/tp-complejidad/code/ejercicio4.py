#Aclaracion: tomo al elemento del centro como la mediana(el valor central) de la lista, no como el elemento que ya esta ubicado en el centro de la lista.

#Estrategia: Primero busco la mediana, y la coloco en el centro de la lista, mientras lo hago coloco todos los menores a la izquierda de él
#y a su derecha los mayores, con logica muy similar al Quicksort. Una vez lo lo ubico en el centro, ya se la cantidad de menores(los que estan a su izquierda), divido
#esa cantidad entre 2 y luego intercambio esa cantidad divida con elementos que estan despues de la mediana, porque se que son mayores al elemento del medio.


def dividirMenores(L):
    n = len(L)
    ubicar_mediana(L)
    cantMenores = ((n - 1) // 2)
    der = n - 1
    for izq in range(cantMenores // 2):
        valorizq = L[izq] 
        L[izq] = L[der]
        L[der] = valorizq
        der = der - 1
    return None
def particion(L, inicio, fin):
    pivote = L[fin]
    i = inicio
    for j in range(inicio, fin):
        if L[j] <= pivote:
            L[i], L[j] = L[j], L[i]
            i += 1

    L[i], L[fin] = L[fin], L[i]
    return i

def ubicar_medianaR(L, inicio, fin, indice_medio):
    if inicio <= fin:
        indice_pivote = particion(L, inicio, fin)
        
        # Caso 1: El pivote cayo exactamente en la posicion de la mediana
        if indice_pivote == indice_medio:
            return
            
        # Caso 2: La mediana esta en la mitad izquierda
        elif indice_pivote > indice_medio:
            ubicar_medianaR(L, inicio, indice_pivote - 1, indice_medio)
            
        # Caso 3: La mediana esta en la mitad derecha
        else:
            ubicar_medianaR(L, indice_pivote + 1, fin, indice_medio)

def ubicar_mediana(L):
    n = len(L)
    
    indice_medio = (n - 1) // 2
    
    ubicar_medianaR(L, 0, n - 1, indice_medio)
    
    return None

A = [6,9,11,8,5,1,7,2,3,10]
dividirMenores(A)
print(A)