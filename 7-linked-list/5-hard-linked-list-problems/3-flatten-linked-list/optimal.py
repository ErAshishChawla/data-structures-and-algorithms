class Node:
    def __init__(self, data):
        self.next = None
        self.bottom = None
        self.data = data

def merge(a, b):
    dummy = Node(-1)
    prev = dummy

    while a is not None and b is not None:
        if a.data <= b.data:
            prev.bottom = a
            a = a.bottom
        else:
            prev.bottom = b
            b = b.bottom
        prev = prev.bottom
        prev.next = None

    prev.bottom = a if b is None else b

    return dummy.bottom

def flatten(head):
    if head is None:
        return None

    while head.next is not None:
        dummy = Node(-1)
        prev = dummy
        start = head

        while start is not None and start.next is not None:
            end = start.next
            nxt = end.next

            # Cleanup
            start.next = None
            end.next = None

            merged = merge(start, end)
            prev.next = merged
            prev = merged
            start = nxt
        
        if start is not None:
            prev.next = start

        head = dummy.next

    return head

