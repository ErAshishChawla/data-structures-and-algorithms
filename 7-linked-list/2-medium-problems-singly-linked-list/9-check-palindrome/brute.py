class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None

def isPalindrome(head: Node|None):
    if head is None or head.next is None:
        return True

    # copy the list
    rev_head: Node | None = None
    rev_tail: Node | None = None

    curr = head
    while curr is not None:
        new_node = Node(curr.val)
        if rev_head is None or rev_tail is None:
            rev_head = new_node
            rev_tail = new_node
            continue

        rev_tail.next = new_node
        rev_tail = new_node
        curr = curr.next

    # Reverse the list
    prev = rev_head
    curr = rev_head.next

    while curr is not None:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next

    rev_head.next = None
    rev_tail = rev_head
    rev_head = prev

    # Loop over both
    curr_a = head
    curr_b = rev_head

    while curr_a is not None and curr_b is not None:
        if curr_a.val != curr_b.val:
            return False

        curr_a = curr_a.next
        curr_b = curr_b.next

    return True


