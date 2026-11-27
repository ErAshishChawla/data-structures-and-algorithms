class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None

    def reverse(self):
        if self.head is None or self.head.next:
            return
        prev = self.head
        curr = self.head.next

        while curr != None:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        self.head.next = None
        self.head = prev
        return
