class Node:
    def __init__(self, val):
        self.next: Node | None = None
        self.val = val

def lengthOfCycle(head: Node | None):
    if head == None:
        return

    idx_map = dict()

    curr = head
    curr_idx = 0

    while curr.next != None:
        if curr in idx_map:
            return curr_idx - idx_map[curr] + 1

        idx_map[curr] = curr_idx
        curr = curr.next
        curr_idx += 1

    return 0