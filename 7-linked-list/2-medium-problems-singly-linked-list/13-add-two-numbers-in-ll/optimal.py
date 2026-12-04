class Node:
    def __init__(self, val):
        self.next = None
        self.val = val

def addTwoNumbers(headA, headB):
    if headA is None:
        return headB

    if headB is None:
        return headA

    res_head = None
    res_tail = None
    currA = headA
    currB = headB
    carry = 0

    while currA is not None or currB is not None or carry!=0:
        total = carry
        if currA is not None:
            total += currA.val
            currA = currA.next

        if currB is not None:
            total += currB.val
            currB = currB.next

        carry = total // 10
        new_node = Node(total % 10)
        if res_head is None or res_tail is None:
            res_head = new_node
            res_tail = new_node
        else:
            res_tail.next = new_node
            res_tail = new_node

    return res_head