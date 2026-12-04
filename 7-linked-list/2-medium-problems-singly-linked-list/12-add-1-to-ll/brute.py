class Node:
    def __init__(self, val):
        self.next = None
        self.val = val

def addDigit(head):
    if head is None:
        return head

    num = 0
    length = 0
    curr = head
    
    while curr is not None:
        digit = curr.val
        num = num * 10 + digit
        length += 1
        curr = curr.next

    num = num + 1

    new_head = None
    temp = num
    while temp > 0 or length > 0:
        digit = temp % 10
        new_node = Node(digit)
        if new_head == None:
            new_head = new_node
        else:
            new_node.next = new_head
            new_head = new_node
        temp = temp // 10
        length -= 1
    
    return new_head
