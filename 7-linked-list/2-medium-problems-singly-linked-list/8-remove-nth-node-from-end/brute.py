class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None

def removeNthNodeFromEnd(head: Node|None, n: int):
    if head is None:
        return head

    # Find the size
    curr = head
    size = 1
    while curr.next is not None:
        curr = curr.next
        size += 1

    # Convert the n
    m = size - n + 1
    
    if m == 1:
        curr = head
        head = head.next
        curr.next = None
        return head

    curr = head
    for _ in range(1, m-1):
        curr = curr.next

    deletion_node = curr.next
    curr.next = curr.next.next
    deletion_node.next = None

    return head