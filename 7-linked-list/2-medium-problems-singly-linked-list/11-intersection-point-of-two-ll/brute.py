class Node:
    def __init__(self, val):
        self.next = None
        self.val = val

def intersection(headA, headB):
    if headA == None or headB == None:
        return None

    prev_nodes = set()

    curr = headA
    while curr != None:
        prev_nodes.add(curr)
        curr = curr.next

    curr = headB
    while curr != None:
        if curr in prev_nodes:
            return curr
        
        curr = curr.next

    return None