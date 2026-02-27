#Бинарное дерево поиска

class TreeNode:
    def __init__(self, key, value=None):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def _get_height(self, node):
        return node.height if node else 0

    def _update_height(self, node):
        if node:
            node.height = 1 + max(
                self._get_height(node.left),
                self._get_height(node.right)
            )

    def _get_balance_factor(self, node):
        return self._get_height(node.left) - self._get_height(node.right) if node else 0

#Вставка элемента
    def insert(self, key, value=None):
        self.root = self._insert_recursive(self.root, key, value)

    def _insert_recursive(self, node, key, value):
        if not node:
            return TreeNode(key, value)

        if key < node.key:
            node.left = self._insert_recursive(node.left, key, value)
        elif key > node.key:
            node.right = self._insert_recursive(node.right, key, value)
        else:
            node.value = value
            return node

        self._update_height(node)
        return node

#Поиск элемента
    def search(self, key):
        node = self._search_recursive(self.root, key)
        return node.value if node else None

    def _search_recursive(self, node, key):
        if not node or node.key == key:
            return node

        if key < node.key:
            return self._search_recursive(node.left, key)
        return self._search_recursive(node.right, key)

#Удаление элемента
    def delete(self, key):
        self.root = self._delete_recursive(self.root, key)

    def _delete_recursive(self, node, key):
        if not node:
            return node

        if key < node.key:
            node.left = self._delete_recursive(node.left, key)
        elif key > node.key:
            node.right = self._delete_recursive(node.right, key)
        else:
            if not node.left:
                return node.right
            if not node.right:
                return node.left

            min_node = self._find_min(node.right)
            node.key = min_node.key
            node.value = min_node.value
            node.right = self._delete_recursive(node.right, min_node.key)

        if not node:
            return node

        self._update_height(node)
        return node

    def _find_min(self, node):
        current = node
        while current.left:
            current = current.left
        return current

#Высота дерева
    def height(self):
        return self._get_height(self.root)

#Проверка сбалансированности
    def is_balanced(self):
        return self._is_balanced_recursive(self.root)

    def _is_balanced_recursive(self, node):
        if not node:
            return True

        balance = self._get_balance_factor(node)
        if abs(balance) > 1:
            return False

        return (self._is_balanced_recursive(node.left) and
                self._is_balanced_recursive(node.right))
        
