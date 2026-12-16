class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None
        self.random: Node | None = None

def copyList(head: Node | None):
    if head is None:
        return None

    dummy = Node(-1)
    tail = dummy

    orig_to_copy = dict()
    curr = head

    while curr is not None:
        # New_node
        new_node = Node(curr.data)

        orig_to_copy[curr] = new_node

        # Attach new node
        tail.next = new_node
        tail = tail.next

        # Move to next node
        curr = curr.next

    curr = head

    while curr is not None:
        if curr.random is not None:
            orig_to_copy[curr].random = orig_to_copy[curr.random]
        curr = curr.next
        
    return dummy.next