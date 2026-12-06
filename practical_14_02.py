class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def append(self, item):
        node = Node(item)
        if self.head is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self.size += 1

    def pop(self, index=-1):
        if self.size == 0:
            raise IndexError("Список порожній")
        if index < 0:
            index += self.size
        if index < 0 or index >= self.size:
            raise IndexError("Індекс поза межами списку")
        if index == 0:
            data = self.head.data
            self.head = self.head.next
            if self.head is None:
                self.tail = None
        else:
            prev = self.head
            for _ in range(index - 1):
                prev = prev.next
            removed = prev.next
            data = removed.data
            prev.next = removed.next
            if removed is self.tail:
                self.tail = prev
        self.size -= 1
        return data

    def to_list(self):
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result

    def __len__(self):
        return self.size

    def __str__(self):
        if self.head is None:
            return "[]"
        items = []
        current = self.head
        while current:
            items.append(str(current.data))
            current = current.next
        return " -> ".join(items)


lst = LinkedList()
for i in range(1, 6):
    lst.append(i * 10)
print("Список:", lst)
print("Розмір:", len(lst))
print("to_list:", lst.to_list())
print("pop():", lst.pop())
print("pop(0):", lst.pop(0))
print("Список:", lst)
print("Розмір:", len(lst))
print("to_list:", lst.to_list())