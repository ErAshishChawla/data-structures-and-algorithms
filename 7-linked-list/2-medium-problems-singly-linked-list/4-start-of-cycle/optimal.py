class Node:
    def __init__(self, val):
        self.next: Node | None = None
        self.val = val


def startOfCycle(head: Node| None):
    if head == None:
        return

    slow = head
    fast = head

    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next

        if slow == fast:
            break

    if fast == None or fast.next == None:
        return

    slow = head
    while slow!=fast:
        slow = slow.next
        fast = fast.next
    
    return slow