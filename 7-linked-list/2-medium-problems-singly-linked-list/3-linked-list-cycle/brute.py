class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None


def checkCycle(head: Node) -> bool:
    if head == None:
        return False

    curr = head
    prev_nodes = set()

    while curr != None:
        if curr in prev_nodes:
            return True

        curr = curr.next
        prev_nodes.add(curr)

    return False
