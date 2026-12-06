class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next

    def __str__(self):
        return str(self.data)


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

    def prepend(self, item):
        node = Node(item, self.head)
        self.head = node
        if self.tail is None:
            self.tail = node
        self.size += 1

    def pop_first(self):
        if self.head is None:
            raise IndexError("Список порожній")
        data = self.head.data
        self.head = self.head.next
        if self.head is None:
            self.tail = None
        self.size -= 1
        return data

    def pop(self, index=-1):
        if self.size == 0:
            raise IndexError("Список порожній")
        if index < 0:
            index += self.size
        if index < 0 or index >= self.size:
            raise IndexError("Індекс поза межами списку")
        if index == 0:
            return self.pop_first()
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
        items = []
        current = self.head
        while current:
            items.append(str(current.data))
            current = current.next
        items.append("None")
        return " -> ".join(items)


linked_list = LinkedList()
linked_list.append(10)
linked_list.append(20)
linked_list.pop_first()
linked_list.prepend(5)
linked_list.append(30)
linked_list.pop()
linked_list.append(40)
print("Linked List:", linked_list)