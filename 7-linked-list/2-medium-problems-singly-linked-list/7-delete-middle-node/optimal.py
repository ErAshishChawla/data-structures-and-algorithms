class Node:
    def __init__(self, val):
        self.next: Node | None = None
        self.val = val

def deleteMiddleNode(head: Node | None):
    if head is None or head.next is None:
        return None

    fast = head
    slow = head
    prev = None

    while fast != None and fast.next != None:
        prev = slow
        slow = slow.next
        fast = fast.next.next

    prev.next = slow.next
    slow.next = None
    return head
    