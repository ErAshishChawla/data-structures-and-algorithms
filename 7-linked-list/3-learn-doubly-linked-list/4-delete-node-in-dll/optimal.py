class Node:
    def __init__(self, data):
        self.next = None
        self.prev = None
        self.data = data

def deleteNode(head, k):
    if head is None:
        return None

    # Walk to the k-th node (1-based)
    curr = head
    for _ in range(k - 1):
        curr = curr.next

    # Rewire neighbors directly (works whether prev or curr.next is None)
    if curr.prev is not None:
        curr.prev.next = curr.next
    else:
        head = curr.next  # k == 1 (deleting the head)

    if curr.next is not None:
        curr.next.prev = curr.prev

    # Detach the removed node
    curr.prev = None
    curr.next = None

    return head