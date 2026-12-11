class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class Queue:
    def __init__(self):
        self.items = []
        self.head = 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        item = self.items[self.head]
        self.head += 1
        return item

    def is_empty(self):
        return self.head == len(self.items)


class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def level_order(self):
        result = []
        if self.root is None:
            return result
        queue = Queue()
        queue.enqueue(self.root)
        while not queue.is_empty():
            node = queue.dequeue()
            result.append(node.key)
            if node.left is not None:
                queue.enqueue(node.left)
            if node.right is not None:
                queue.enqueue(node.right)
        return result

    def level_order_by_levels(self):
        levels = []
        if self.root is None:
            return levels
        queue = Queue()
        queue.enqueue(self.root)
        while not queue.is_empty():
            size = len(queue.items) - queue.head
            level = []
            for _ in range(size):
                node = queue.dequeue()
                level.append(node.key)
                if node.left is not None:
                    queue.enqueue(node.left)
                if node.right is not None:
                    queue.enqueue(node.right)
            levels.append(level)
        return levels

    def height(self):
        return self._height(self.root)

    def _height(self, node):
        if node is None:
            return -1
        return 1 + max(self._height(node.left), self._height(node.right))


if __name__ == "__main__":
    tree = BST()
    for k in [50, 30, 70, 20, 40, 60, 80, 10]:
        tree.insert(k)

    print(tree.level_order())
    print(tree.level_order_by_levels())
    print(tree.height())

    chain = BST()
    for k in [1, 2, 3, 4, 5]:
        chain.insert(k)
    print(chain.height())