from collections import deque  # (se usa en el punto 3, aquí no es obligatorio)

#
class BinaryTreeNode:
    def __init__(self, data, left=None, right=None):
        self.data  = data
        self.left  = left
        self.right = right

def preorden(node, out=None):
    """DLR: visita -> izquierda -> derecha"""
    if out is None:
        out = []
    if node is not None:
        out.append(node.data)
        preorden(node.left, out)
        preorden(node.right, out)
    return out

def inorden(node, out=None):
    """LDR: izquierda -> visita -> derecha"""
    if out is None:
        out = []
    if node is not None:
        inorden(node.left, out)
        out.append(node.data)
        inorden(node.right, out)
    return out

def postorden(node, out=None):
    """LRD: izquierda -> derecha -> visita"""
    if out is None:
        out = []
    if node is not None:
        postorden(node.left, out)
        postorden(node.right, out)
        out.append(node.data)
    return out


def FindMaximumItem(node):
    """Máximo valor del árbol. Devuelve None si está vacío."""
    if node is None:
        return None
    left_max  = FindMaximumItem(node.left)
    right_max = FindMaximumItem(node.right)
    current   = node.data
    values = [v for v in (left_max, right_max, current) if v is not None]
    return max(values) if values else None

def FindItem(node, target):
    """True si target está en el árbol, False si no."""
    if node is None:
        return False
    if node.data == target:
        return True
    return FindItem(node.left, target) or FindItem(node.right, target)

def GetSize(node):
    """Cantidad total de nodos."""
    if node is None:
        return 0
    return 1 + GetSize(node.left) + GetSize(node.right)

def GetSum(node):
    """Suma de todos los valores (nodos numéricos)."""
    if node is None:
        return 0
    return node.data + GetSum(node.left) + GetSum(node.right)

if __name__ == "__main__":
    # Casos borde
    empty = None
    single = BinaryTreeNode(42)

    # Árbol A
    A = BinaryTreeNode(
        1,
        left=BinaryTreeNode(2, BinaryTreeNode(4), BinaryTreeNode(5)),
        right=BinaryTreeNode(3, BinaryTreeNode(6), BinaryTreeNode(7))
    )

    # Árbol B
    B = BinaryTreeNode(
        8,
        left=BinaryTreeNode(8,
            left=BinaryTreeNode(2),
            right=BinaryTreeNode(8, left=BinaryTreeNode(4))
        ),
        right=BinaryTreeNode(3, right=BinaryTreeNode(9))
    )

    # Recorridos (solo de ejemplo en A)
    print("Preorden A:", preorden(A))     # [1,2,4,5,3,6,7]
    print("Inorden A:", inorden(A))       # [4,2,5,1,6,3,7]
    print("Postorden A:", postorden(A))   # [4,5,2,6,7,3,1]

    # ---- Validaciones FindMaximumItem / FindItem / GetSize / GetSum ----
    # empty
    assert GetSize(empty) == 0
    assert GetSum(empty) == 0
    assert FindMaximumItem(empty) is None
    assert FindItem(empty, 10) is False

    # single
    assert GetSize(single) == 1
    assert GetSum(single) == 42
    assert FindMaximumItem(single) == 42
    assert FindItem(single, 42) is True

    # A
    print("[A] GetSize:", GetSize(A))                 
    print("[A] GetSum:", GetSum(A))                   
    print("[A] Max:", FindMaximumItem(A))             
    print("[A] FindItem(6):", FindItem(A, 6))         
    assert GetSize(A) == 7
    assert GetSum(A) == 28
    assert FindMaximumItem(A) == 7
    assert FindItem(A, 6) is True

    # B
    print("[B] GetSize:", GetSize(B))                 
    print("[B] GetSum:", GetSum(B))                   
    print("[B] Max:", FindMaximumItem(B))            
    print("[B] FindItem(8):", FindItem(B, 8))         
    assert GetSize(B) == 6
    assert GetSum(B) == 42
    assert FindMaximumItem(B) == 9
    assert FindItem(B, 8) is True

    print("\n  PARTE 1 OK: todas las pruebas pasaron.")
