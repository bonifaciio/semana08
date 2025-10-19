
class BinaryTreeNode:
    def __init__(self, data, left=None, right=None):
        self.data  = data
        self.left  = left
        self.right = right

def height(node):
    """Altura en niveles: vacío=0, solo raíz=1"""
    if node is None:
        return 0
    return 1 + max(height(node.left), height(node.right))

def count_leaves(node):
    """Cantidad de hojas (nodos sin hijos)"""
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaves(node.left) + count_leaves(node.right)

def count_single_child(node):
    """Nodos con EXACTAMENTE un hijo"""
    if node is None:
        return 0
    left, right = node.left, node.right
    single = 1 if (left is None) ^ (right is None) else 0
    return single + count_single_child(left) + count_single_child(right)

# ----------------------------
# Árboles de prueba
# ----------------------------
# Caso borde: árbol vacío
empty = None

# Caso borde: un solo nodo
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
print("\n--- PARTE 2: Recursión ---")


print("height(empty)  =", height(empty))   
print("height(single) =", height(single))  
print("height(A)      =", height(A))       
print("height(B)      =", height(B))       
assert height(empty)  == 0
assert height(single) == 1
assert height(A)      == 3
assert height(B)      == 4


print("count_leaves(empty)  =", count_leaves(empty))   
print("count_leaves(single) =", count_leaves(single))  
print("count_leaves(A)      =", count_leaves(A))       
print("count_leaves(B)      =", count_leaves(B))       
assert count_leaves(empty)  == 0
assert count_leaves(single) == 1
assert count_leaves(A)      == 4
assert count_leaves(B)      == 3


print("count_single_child(empty)  =", count_single_child(empty))   
print("count_single_child(single) =", count_single_child(single))  
print("count_single_child(A)      =", count_single_child(A))       
print("count_single_child(B)      =", count_single_child(B))       
assert count_single_child(empty)  == 0
assert count_single_child(single) == 0
assert count_single_child(A)      == 0
assert count_single_child(B)      == 2

print("\nPARTE 2 OK: todas las pruebas pasaron.")
