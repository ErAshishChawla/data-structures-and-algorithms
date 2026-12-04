class Node:
    def __init__(self, val):
        self.next = None
        self.val = val

def reverse(head):
    if head is None:
        return head

    curr = head
    prev = None

    while curr is not None:
        next = curr.next
        curr.next = prev
        prev = curr
        curr = next
    
    return prev

def addDigit(head):
    if head is None:
        return head

    head = reverse(head)

    curr = head
    carry = 1

    while curr is not None:
        curr.val += carry
        
        if curr.val > 9:
            curr.val = 0
        else:
            carry = 0
            break

        curr = curr.next

    head = reverse(head)

    if carry == 1:
        new_node = Node(1)
        new_node.next = head
        head = new_node

    return head