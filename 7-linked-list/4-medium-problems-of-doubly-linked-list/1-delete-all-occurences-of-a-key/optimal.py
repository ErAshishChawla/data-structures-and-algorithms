def deleteAllOccur(head, x):
    if head is None:
        return head

    curr = head
    while curr is not None:
        if curr.data == x:
            if curr.prev is not None:
                curr.prev.next = curr.next
            else:
                head = curr.next

            if curr.next is not None:
                curr.next.prev = curr.prev

            prev = curr
            curr = curr.next
            
            prev.next = None
            prev.prev = None
        else:
            curr = curr.next

    return head
