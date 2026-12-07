class Node:
    def __init__(self, data):
        self.prev = None
        self.next = None
        self.data = data

def removeDuplicates(head):
    if head is None:
        return head

    curr = head
    while curr is not None and curr.next is not None:
        if curr.data != curr.next.data:
            curr = curr.next
        else:
            nxt = curr.next
            curr.next = nxt.next
            if nxt.next is not None:
                nxt.next.prev = curr
            nxt.next = None
            nxt.prev = None
    return head
