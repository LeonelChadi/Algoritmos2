class AVLTree:
    root = None
class AVLNode:
    parent = None
    leftnode = None
    rightnode = None
    key = None
    value = None
    bf = None

def rotateLeft(Tree,avlnode):
    derecho = avlnode.rightnode
    avlnode.rightnode = derecho.leftnode
    if derecho.leftnode is not None:
        derecho.leftnode.parent = avlnode
    derecho.parent = avlnode.parent
    if avlnode.parent is None:
        Tree.root = derecho
    elif avlnode == avlnode.parent.leftnode:
        avlnode.parent.leftnode = derecho
    else:
        avlnode.parent.rightnode = derecho
    derecho.leftnode = avlnode
    avlnode.parent = derecho

    return derecho

def rotateRight(Tree, avlnode):
    izquierdo = avlnode.leftnode
    avlnode.leftnode = izquierdo.rightnode
    if izquierdo.rightnode is not None:
        izquierdo.rightnode.parent = avlnode
    izquierdo.parent = avlnode.parent
    if avlnode.parent is None:
        Tree.root = izquierdo
    elif avlnode == avlnode.parent.rightnode:
        avlnode.parent.rightnode = izquierdo
    else:
        avlnode.parent.leftnode = izquierdo
    izquierdo.rightnode = avlnode
    avlnode.parent = izquierdo

    return izquierdo

def calculateBalance(AVLTree):
    root = AVLTree.root
    calculateBalanceR(root)
    return AVLTree

def calculateBalanceR(avlnode):
    if avlnode == None:
        return -1
    h_izq = calculateBalanceR(avlnode.leftnode)
    h_der = calculateBalanceR(avlnode.rightnode)

    avlnode.bf = h_der - h_izq
    return None

def reBalance(AVLTree):
    calculateBalance(AVLTree)
    reBalanceR(AVLTree, AVLTree.root)
    return AVLTree

def reBalanceR(Tree, avlnode):
    if avlnode is None:
        return None
    
    reBalanceR(Tree, avlnode.leftnode)
    reBalanceR(Tree, avlnode.rightnode)

    if avlnode.bf < -1:
        if avlnode.rightnode.bf > 0:
            rotateRight(Tree, avlnode.rightnode)
            rotateLeft(Tree, avlnode)
        else:
            rotateLeft(Tree, avlnode)
    elif avlnode.bf > 1:
        if avlnode.leftnode.bf < 0:
            rotateLeft(Tree, avlnode.leftnode)
            rotateRight(Tree, avlnode)
        else:
            rotateRight(Tree, avlnode)
    return None


def insertR(AVLTree, newNode,currentNode):
    if newNode.key > currentNode.key:
        if currentNode.rightnode == None:
            currentNode.rightnode = newNode
            newNode.parent = currentNode
            updateBalance(AVLTree, newNode)
            return newNode.key
        else:
            return insertR(AVLTree, newNode,currentNode.rightnode)
    else:
        if currentNode.leftnode == None:
            currentNode.leftnode = newNode
            newNode.parent = currentNode
            updateBalance(AVLTree, newNode)
            return newNode.key
        else:
            return insertR(AVLTree, newNode,currentNode.leftnode)

def insert(AVLTree, element, key):
    newNode = AVLNode()
    newNode.key = key
    newNode.value = element
    if AVLTree.root == None:
        AVLTree.root = newNode
        return newNode.key
    return insertR(AVLTree, newNode, AVLTree.root)


def deleteKeyR(AVLTree, currentNode, key):
    if currentNode is None:
        return None
        
    if key > currentNode.key:
        return deleteKeyR(AVLTree, currentNode.rightnode, key)
    elif key < currentNode.key:
        return deleteKeyR(AVLTree, currentNode.leftnode, key)
    else:
        # Encontramos el nodo a eliminar
        # Caso 1: 0 hijos Nodo hoja
        if currentNode.leftnode is None and currentNode.rightnode is None:
            if currentNode.parent is not None: # Verifico que no sea la raiz
                if currentNode.parent.leftnode == currentNode:
                    currentNode.parent.leftnode = None
                else:
                    currentNode.parent.rightnode = None
            else:
                AVLTree.root = None # Es la raiz
            return currentNode.key
            
        # Caso 2: 1 hijo Solo hijo derecho
        elif currentNode.leftnode is None and currentNode.rightnode is not None:
            if currentNode.parent is not None: # Verifico que no sea la raiz
                if currentNode.parent.leftnode == currentNode:
                    currentNode.parent.leftnode = currentNode.rightnode
                else:
                    currentNode.parent.rightnode = currentNode.rightnode
                currentNode.rightnode.parent = currentNode.parent
            else:
                AVLTree.root = currentNode.rightnode # Es la raiz
                currentNode.rightnode.parent = None
                
            currentNode.parent = None # Desvinculo
            return currentNode.key
            
        # Caso 3: 1 hijo Solo hijo izquierdo
        elif currentNode.leftnode is not None and currentNode.rightnode is None:
            if currentNode.parent is not None: # Verifico que no sea la raiz
                if currentNode.parent.leftnode == currentNode:
                    currentNode.parent.leftnode = currentNode.leftnode
                else:
                    currentNode.parent.rightnode = currentNode.leftnode
                currentNode.leftnode.parent = currentNode.parent
            else:
                AVLTree.root = currentNode.leftnode # Es la raiz
                currentNode.leftnode.parent = None
                
            currentNode.parent = None # Desvinculo
            return currentNode.key
            
        # Caso 4: 2 hijos
        else:
            sucesor = currentNode.rightnode
            while sucesor.leftnode is not None:
                sucesor = sucesor.leftnode
                
            key_return = currentNode.key

            currentNode.key = sucesor.key
            currentNode.value = sucesor.value
            
            child_sucesor = sucesor.rightnode
            
            if sucesor.parent.leftnode == sucesor:
                sucesor.parent.leftnode = child_sucesor
            else:
                sucesor.parent.rightnode = child_sucesor
                
            if child_sucesor is not None:
                child_sucesor.parent = sucesor.parent
                
            sucesor.parent = None
            
            return key_return

def deleteKey(AVLTree, key):
    deleted = deleteKeyR(AVLTree, AVLTree.root, key)
  
    if deleted is not None:
        reBalance(AVLTree)
        
    return deleted


def searchR(avlnode, key):
    if avlnode is None:
        return None

    if avlnode.key == key:
        return avlnode.value
    elif avlnode.key > key:
        return searchR(avlnode.leftnode, key)
    else:
        return searchR(avlnode.rightnode, key)


def search(AVLTree, key):
    return searchR(AVLTree.root, key)

def rebalanceNode(AVLTree, avlnode):
    if avlnode.bf < -1:
        if avlnode.leftnode is not None and avlnode.leftnode.bf > 0:
            rotateLeft(AVLTree, avlnode.leftnode)
            rotateRight(AVLTree, avlnode)
        else:
            rotateRight(AVLTree, avlnode)
            
    elif avlnode.bf > 1:
        if avlnode.rightnode is not None and avlnode.rightnode.bf < 0:
            rotateRight(AVLTree, avlnode.rightnode)
            rotateLeft(AVLTree, avlnode)
        else:
            rotateLeft(AVLTree, avlnode)

def updateBalance(AVLTree, node):
    if node.bf < -1 or node.bf > 1:
        rebalanceNode(AVLTree, node)
        return
    
    if node.parent is not None:
        if node == node.parent.leftnode:
            node.parent.bf -= 1
        elif node == node.parent.rightnode:
            node.parent.bf += 1

        if node.parent.bf != 0:
            updateBalance(AVLTree, node.parent)
