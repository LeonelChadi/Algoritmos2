def merge_sort(A):
    if len(A) > 1:
        medio = len(A) // 2
        mitad_izq = A[:medio]
        mitad_der = A[medio:]

        merge_sort(mitad_izq)
        merge_sort(mitad_der)

        i = 0
        j = 0
        k = 0

        while i < len(mitad_izq) and j < len(mitad_der):
            if mitad_izq[i] < mitad_der[j]:
                A[k] = mitad_izq[i]
                i += 1
            else:
                A[k] = mitad_der[j]
                j += 1
            k += 1

        while i < len(mitad_izq):
            A[k] = mitad_izq[i]
            i += 1
            k += 1

        while j < len(mitad_der):
            A[k] = mitad_der[j]
            j += 1
            k += 1

def Contiene_Suma(A, n):
    # Ordenamos la lista para recorrela luego en orden
    merge_sort(A)
    
    #Inicializamos los dos punteros a los extremos
    izq = 0
    der = len(A) - 1
    
    #Recorremos mientras los punteros no se crucen
    while izq < der:
        suma_actual = A[izq] + A[der]
        
        #Caso 1: Encontramos el par exacto
        if suma_actual == n:
            return True
            
        # Caso 2: La suma es menor, necesitamos un numero mas grande
        elif suma_actual < n:
            izq += 1
            
        # Caso 3: La suma es mayor, necesitamos un numero mas chico
        else:
            der -= 1
            
    # Si los punteros se cruzan y no se encontro el par
    return False
A = [1,3,4,5,6]
print(Contiene_Suma(A,7))

