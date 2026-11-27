class Node:
    def __init__(self, value):
        self.next: Node | None = None
        self.value = value


def startOfCycle(head: Node):
    if head == None:
        return

    list_set = set()

    curr = head

    while curr != None:
        if curr in list_set:
            return curr

        list_set.add(curr)
        curr = curr.next

    return