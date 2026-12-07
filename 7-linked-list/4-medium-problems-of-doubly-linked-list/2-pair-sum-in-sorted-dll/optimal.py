class Node:
    def __init__(self, data):
        self.prev = None
        self.next = None
        self.data = data

def givenSumPairs(head, target):
    res = []
    if head is None:
        return res

    tail = head
    while tail.next is not None:
        tail = tail.next

    left = head
    right = tail

    while left != right and right.next != left:
        total = left.data + right.data
        if total == target:
            res.append([left.data, right.data])
            left = left.next
            right = right.prev
        elif total < target:
            left = left.next
        else:
            right = right.prev
    
    return res