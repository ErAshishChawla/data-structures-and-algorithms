class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def getCount(head):
    if head is None:
        return 0

    count = 1
    curr = head

    while curr.next is not None:
        curr = curr.next
        count += 1

    return count