class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def checkCycle(head: Node) -> bool:
    if head == None:
        return False

    fast = head
    slow = head

    while fast != None and fast.next != None:
        fast = fast.next.next
        slow = slow.next

        if fast == slow:
            return True

    return False
