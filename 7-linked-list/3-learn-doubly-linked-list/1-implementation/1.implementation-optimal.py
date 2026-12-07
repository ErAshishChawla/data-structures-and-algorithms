class Node:
    def __init__(self, val):
        self.prev: Node | None = None
        self.next: Node | None = None
        self.val = val

class DoublyLinkedList:
    def __init__(self):
        self.head: Node | None = None
        self.tail: Node | None = None
        self.size = 0

    def insert(self, index, val):
        if index < 0 or index > self.size:
            return

        new_node = Node(val)

        if self.size == 0:
            self.head = new_node
            self.tail = new_node
            self.size += 1
            return

        if index == 0:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
            self.size += 1
            return

        if index == self.size:
            self.tail.next = new_node
            new_node.prev = self.tail
            self.tail = new_node
            self.size += 1
            return

        curr = self.head
        for _ in range(0, index - 1):
            curr = curr.next
        
        next = curr.next
        curr.next = new_node
        new_node.prev = curr
        next.prev = new_node
        new_node.next = next
        self.size+=1

        return

    def append(self, val):
        return self.insert(self.size, val)

    def remove(self, val):
        if self.size <= 0:
            return

        curr = self.head

        while curr is not None and curr.val != val:
            curr = curr.next

        if curr is None:
            return

        if self.size == 1:
            self.head = None
            self.tail = None
        elif curr == self.head:
            nxt = curr.next
            curr.next = None
            nxt.prev = None
            self.head = nxt
        elif curr == self.tail:
            prev = curr.prev
            curr.prev = None
            prev.next = None
            self.tail = prev
        else:
            prev = curr.prev
            nxt = curr.next
            prev.next = nxt
            nxt.prev = prev
            curr.prev = None
            curr.next = None

        self.size -= 1

        return