class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    def push(self, item):
        node = Node(item)
        node.next = self.top
        self.top = node
        self.size += 1

    def pop(self):
        if self.is_empty():
            raise IndexError("Стек порожній")
        data = self.top.data
        self.top = self.top.next
        self.size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise IndexError("Стек порожній")
        return self.top.data

    def is_empty(self):
        return self.top is None

    def __len__(self):
        return self.size

    def __str__(self):
        items = []
        current = self.top
        while current:
            items.append(str(current.data))
            current = current.next
        return "[" + ", ".join(items) + "]"


class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def enqueue(self, item):
        node = Node(item)
        if self.tail:
            self.tail.next = node
        else:
            self.head = node
        self.tail = node
        self.size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("Черга порожня")
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return data

    def peek(self):
        if self.is_empty():
            raise IndexError("Черга порожня")
        return self.head.data

    def is_empty(self):
        return self.head is None

    def __len__(self):
        return self.size

    def __str__(self):
        items = []
        current = self.head
        while current:
            items.append(str(current.data))
            current = current.next
        return "[" + ", ".join(items) + "]"


stack = Stack()
for i in range(1, 6):
    stack.push(i)
print("Стек:", stack)
print("Вершина:", stack.peek())
print("Видалено:", stack.pop())
print("Стек:", stack)
print("Розмір:", len(stack))

queue = Queue()
for i in range(1, 6):
    queue.enqueue(i)
print("Черга:", queue)
print("Початок:", queue.peek())
print("Видалено:", queue.dequeue())
print("Черга:", queue)
print("Розмір:", len(queue))