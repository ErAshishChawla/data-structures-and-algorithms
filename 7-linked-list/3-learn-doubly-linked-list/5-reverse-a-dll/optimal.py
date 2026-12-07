def reverseDLL(head):
    if head is None:
        return head

    curr = head
    prev = None
    while curr is not None:
        nxt = curr.next
        curr.prev = nxt
        curr.next = prev
        prev = curr
        curr = nxt
    
    head = prev
    return head