class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None

def removeNthNodeFromEnd(head: Node|None, n: int):
    if head is None:
        return head

    slow = head
    fast = head
    # head start
    for _ in range(0, n):
        fast = fast.next

    if fast is None:
        head = head.next
        return head

    while fast.next is not None:
        fast = fast.next
        slow = slow.next
    
    slow.next = slow.next.next
    return head