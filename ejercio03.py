# =============================
# PARTE 3 - BFS (COMPLETO)
# =============================
from collections import deque

class BinaryTreeNode:
    def __init__(self, data, left=None, right=None):
        self.data  = data
        self.left  = left
        self.right = right

def FindParItem(root):
    """Cantidad de números PARES en el árbol (BFS)"""
    if root is None:
        return 0
    q = deque([root])
    count = 0
    while q:
        node = q.popleft()
        if isinstance(node.data, int) and node.data % 2 == 0:
            count += 1
        if node.left:  q.append(node.left)
        if node.right: q.append(node.right)
    return count

def FindImparItem(root):
    """Cantidad de números IMPARES en el árbol (BFS)"""
    if root is None:
        return 0
    q = deque([root])
    count = 0
    while q:
        node = q.popleft()
        if isinstance(node.data, int) and node.data % 2 != 0:
            count += 1
        if node.left:  q.append(node.left)
        if node.right: q.append(node.right)
    return count

def GetSumaPares(root):
    """Suma de todos los números PARES del árbol (BFS)"""
    if root is None:
        return 0
    q = deque([root])
    total = 0
    while q:
        node = q.popleft()
        if isinstance(node.data, int) and node.data % 2 == 0:
            total += node.data
        if node.left:  q.append(node.left)
        if node.right: q.append(node.right)
    return total

# ----------------------------
# Árboles de prueba
# ----------------------------
# Caso borde: árbol vacío
empty = None

# Caso borde: un solo nodo (par)
single = BinaryTreeNode(42)

# Árbol A (balanceado)
#          1
#        /   \
#       2     3
#      / \   / \
#     4  5  6  7
A = BinaryTreeNode(
    1,
    left=BinaryTreeNode(2, BinaryTreeNode(4), BinaryTreeNode(5)),
    right=BinaryTreeNode(3, BinaryTreeNode(6), BinaryTreeNode(7))
)

# Árbol B (desbalanceado, con repetidos)
#           8
#         /   \
#        8     3
#       / \     \
#      2   8     9
#         /
#        4
B = BinaryTreeNode(
    8,
    left=BinaryTreeNode(8,
        left=BinaryTreeNode(2),
        right=BinaryTreeNode(8, left=BinaryTreeNode(4))
    ),
    right=BinaryTreeNode(3, right=BinaryTreeNode(9))
)

# ----------------------------
# Pruebas y validaciones
# ----------------------------
print("\n--- PARTE 3: BFS ---")


print("FindParItem(empty)   =", FindParItem(empty))     
print("FindImparItem(empty) =", FindImparItem(empty))   
print("GetSumaPares(empty)  =", GetSumaPares(empty))   
assert FindParItem(empty)   == 0
assert FindImparItem(empty) == 0
assert GetSumaPares(empty)  == 0


print("FindParItem(single)   =", FindParItem(single))   
print("FindImparItem(single) =", FindImparItem(single)) 
print("GetSumaPares(single)  =", GetSumaPares(single))  
assert FindParItem(single)   == 1
assert FindImparItem(single) == 0
assert GetSumaPares(single)  == 42

print("FindParItem(A)   =", FindParItem(A))             
print("FindImparItem(A) =", FindImparItem(A))           
print("GetSumaPares(A)  =", GetSumaPares(A))            
assert FindParItem(A)   == 3
assert FindImparItem(A) == 4
assert GetSumaPares(A)  == 12

# B
print("FindParItem(B)   =", FindParItem(B))             
print("FindImparItem(B) =", FindImparItem(B))           
print("GetSumaPares(B)  =", GetSumaPares(B))           
assert FindParItem(B)   == 5
assert FindImparItem(B) == 2
assert GetSumaPares(B)  == 30

print("\n PARTE 3 OK: todas las pruebas pasaron.")
