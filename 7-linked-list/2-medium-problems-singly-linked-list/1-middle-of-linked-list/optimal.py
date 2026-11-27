class Node:
    def __init__(self, val):
        self.val = None
        self.next: Node | None = None


class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None

    def middle(self):
        if self.head is None:
            return

        slow = self.head
        fast = self.head

        while fast != None and fast.next != None:
            slow = slow.next
            fast = fast.next.next

        return slow
