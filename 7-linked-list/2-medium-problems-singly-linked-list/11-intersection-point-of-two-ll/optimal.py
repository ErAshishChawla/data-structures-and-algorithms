class Node:
    def __init__(self, val):
        self.next = None
        self.val = val

def intersection(headA, headB):
    if headA == None or headB == None:
        return None

    currA = headA
    currB = headB

    while currA != currB:
        if currA == None:
            currA = headB
        else:
            currA = currA.next

        if currB == None:
            currB = headA
        else:
            currB = currB.next
    
    return currA