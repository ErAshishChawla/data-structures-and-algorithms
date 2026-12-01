class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None

def isPalindrome(head: Node|None):
    if head is None or head.next is None:
        return True

    fast = head
    slow = head

    # Find Middle
    while fast is not None and fast.next is not None:
        fast = fast.next.next
        slow = slow.next

    right = slow if fast is None else slow.next

    # Reverse from middle till end
    prev = None
    curr = right

    while curr is not None:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    
    left = head
    right = prev

    while right is not None:
        if left.val != right.val:
            return False

        left = left.next
        right = right.next

    return True

