class Node:
    def __init__(self, val):
        self.next: Node | None = None
        self.val = val

def lengthOfCycle(head: Node | None):
    if head == None:
        return 0

    fast = head
    slow = head

    while fast != None and fast.next != None:
        slow = slow.next
        fast = fast.next.next

        if fast == slow:
            break

    if fast == None or fast.next == None:
        return 0

    curr_idx = 1
    fast = fast.next

    while fast != slow:
        curr_idx += 1
        fast = fast.next

    return curr_idx


