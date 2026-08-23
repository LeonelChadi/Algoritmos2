def contieneSuma(A,n):
    yaRecorridos = set()
    for i in A:
        complemento = n - i
        #Verifico que el complemento este en el set
        if complemento in yaRecorridos:
            return True
        yaRecorridos.add(i)
    return False

A = [1,3,4,5,6]
print(contieneSuma(A,7))

