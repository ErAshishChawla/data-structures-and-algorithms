def rightRotate(head, k):
    if head is None:
        return None

    size = 0
    curr = head
    # Count size
    while curr is not None:
        size += 1
        curr = curr.next

    k = k % size

    if k == 0:
        return head

    slow = head
    fast = head

    for _ in range(0, k):
        fast = fast.next

    while fast.next is not None:
        slow = slow.next
        fast = fast.next

    nxt = slow.next
    fast.next = head
    slow.next = None
    head = nxt
    return head

    
        