
from graphviz import Digraph
import random

class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # ------------------------------
    # INSERT
    # ------------------------------
    def insert(self, value):
        if self.root is None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, current, value):
        if value < current.value:
            if current.left is None:
                current.left = Node(value)
            else:
                self._insert(current.left, value)
        else:
            if current.right is None:
                current.right = Node(value)
            else:
                self._insert(current.right, value)

    # ------------------------------
    # SEARCH
    # ------------------------------
    def search(self, value):
        return self._search(self.root, value)

    def _search(self, current, value):
        if current is None:
            return None
        if value == current.value:
            return current
        elif value < current.value:
            return self._search(current.left, value)
        else:
            return self._search(current.right, value)

    # ------------------------------
    # DELETE
    # ------------------------------
    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, current, value):
        if current is None:
            return None

        if value < current.value:
            current.left = self._delete(current.left, value)

        elif value > current.value:
            current.right = self._delete(current.right, value)

        else:
            # Caso 1: Nó folha
            if current.left is None and current.right is None:
                return None

            # Caso 2: 1 filho
            if current.left is None:
                return current.right
            if current.right is None:
                return current.left

            # Caso 3: 2 filhos
            successor = self._min_value_node(current.right)
            current.value = successor.value
            current.right = self._delete(current.right, successor.value)

        return current

    def _min_value_node(self, node):
        while node.left:
            node = node.left
        return node

    # ------------------------------
    # HEIGHT
    # ------------------------------
    def height(self):
        return self._height(self.root)

    def _height(self, current):
        if current is None:
            return -1
        return 1 + max(self._height(current.left), self._height(current.right))

    # ------------------------------
    # DEPTH
    # ------------------------------
    def depth(self, value):
        return self._depth(self.root, value, 0)

    def _depth(self, current, value, d):
        if current is None:
            return None
        if value == current.value:
            return d
        elif value < current.value:
            return self._depth(current.left, value, d+1)
        else:
            return self._depth(current.right, value, d+1)

    # ------------------------------
    # VISUALIZAÇÃO COM GRAPHVIZ
    # ------------------------------
    def visualize(self, title="BST"):
        dot = Digraph(comment=title)
        self._visualize(self.root, dot)
        filename = dot.render(title, format="png", cleanup=True)
        print(f"Árvore gerada: {filename}")

    def _visualize(self, node, dot):
        if node is None:
            return

        dot.node(str(node.value), str(node.value))

        if node.left:
            dot.edge(str(node.value), str(node.left.value))
            self._visualize(node.left, dot)

        if node.right:
            dot.edge(str(node.value), str(node.right.value))
            self._visualize(node.right, dot)


# ============================================
# DEMONSTRAÇÃO DA ÁRVORE COM VALORES FIXOS
# ============================================

print("\n=== ÁRVORE COM VALORES FIXOS ===")
fixed_values = [55, 30, 80, 20, 45, 70, 90]
bst_fixed = BinarySearchTree()

for v in fixed_values:
    bst_fixed.insert(v)

print("Árvore inicial gerada em 'BST_Fixa.png'")
bst_fixed.visualize("BST_Fixa")

# Demonstração de operações
print("\nBusca por 45:", "Encontrado" if bst_fixed.search(45) else "Não encontrado")

print("Removendo o valor 30...")
bst_fixed.delete(30)
bst_fixed.visualize("BST_Fixa_Apos_Remocao")

print("Inserindo o valor 50...")
bst_fixed.insert(50)
bst_fixed.visualize("BST_Fixa_Apos_Insercao")

print("Altura da árvore:", bst_fixed.height())
print("Profundidade do nó 45:", bst_fixed.depth(45))


# ============================================
# ÁRVORE ALEATÓRIA
# ============================================

print("\n=== ÁRVORE COM VALORES RANDÔMICOS ===")
random_values = random.sample(range(1, 200), 15)
print("Valores aleatórios:", random_values)

bst_random = BinarySearchTree()
for v in random_values:
    bst_random.insert(v)

bst_random.visualize("BST_Aleatoria")

print("Altura da árvore aleatória:", bst_random.height())
