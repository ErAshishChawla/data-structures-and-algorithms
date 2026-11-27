class Node:
    def __init__(self, val: int):
        self.val = val
        self.next: Node | None = None

class SinglyLinkedList:
    def __init__(self):
        self.head:Node | None = None
        self.tail:Node | None = None
        self.items = 0


    def get(self, index: int) -> int:
        if index < 0 or index >= self.items:
            return -1
        if index == 0:
            return self.head.val
        if index == self.items - 1:
            return self.tail.val

        curr = self.head
        for _ in range(0, index):
            curr = curr.next

        return curr.val

    def addAtIndex(self, index: int, val:int) -> None:
        if index < 0 or index > self.items:
            raise IndexError("Index out of bounds")

        new_node = Node(val)

        if self.items == 0 and index == 0:
            self.head = new_node
            self.tail = new_node
            self.items += 1
            return

        if index == 0:
            new_node.next = self.head
            self.head = new_node
            self.items += 1
            return

        if index == self.items:
            self.tail.next = new_node
            self.tail = new_node
            self.items += 1
            return

        curr = self.head
        for _ in range(0, index-1):
            curr = curr.next
        
        new_node.next = curr.next
        curr.next = new_node
        self.items += 1

    def deleteAtIndex(self, index:int) -> None:
        if index < 0 or index >= self.items:
            raise IndexError("Index out of bounds")

        # This works because if item is singular
        # then index can only be 0 from above
        if self.items == 1:
            self.head = None
            self.tail = None
            self.items -= 1
            return

        if index == 0:
            self.head = self.head.next
            self.items -=1
            return

        curr = self.head
        for _ in range(index - 1):
            curr = curr.next

        curr.next = curr.next.next
        if index == self.items - 1:
            self.tail = curr
        self.items -=1

    def addAtHead(self, val:int) -> None:
        self.addAtIndex(0, val)

    def addAtTail(self, val) -> None:
        self.addAtIndex(self.items, val)


