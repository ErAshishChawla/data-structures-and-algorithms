class Node:
    def __init__(self, data):
        self.next = None
        self.bottom = None
        self.data = data

def merge(a, b):
    dummy = Node(-1)
    tail = dummy

    while a is not None and b is not None:
        if a.data <= b.data:
            tail.bottom = a
            a = a.bottom
        else:
            tail.bottom = b
            b = b.bottom
        tail = tail.bottom
        tail.next = None

    tail.bottom = a if a is not None else b
    return dummy.bottom

def flatten(head):
    if head is None:
        return head

    curr_head = head
    while curr_head.next is not None:
        nxt_head = curr_head.next
        rem_head = nxt_head.next

        # extract the merging list
        nxt_head.next = None
        curr_head = merge(curr_head, nxt_head)
        curr_head.next = rem_head
        
    return curr_head
