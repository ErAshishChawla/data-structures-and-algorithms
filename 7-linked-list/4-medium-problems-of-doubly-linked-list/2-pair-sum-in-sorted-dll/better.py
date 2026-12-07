class Node:
    def __init__(self, data):
        self.prev = None
        self.next = None
        self.data = data

def givenSumPairs(head, target):
    res = []
    if head is None:
        return res

    complements = set()
    curr = head
    while curr is not None:
        complement = target - curr.data
        if complement in complements:
            res.append([complement, curr.data])
        else:
            complements.add(curr.data)
        curr = curr.next
    res.sort()
    return res
            