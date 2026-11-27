class Node:
    def __init__(self, data:int):
        self.data = data
        self.next = None

def searchKey(head:Node | None, key:int):
    if head is None:
        return False

    curr = head
    while curr is not None:
        if curr.data == key:
            return True

        curr = curr.next

    return False