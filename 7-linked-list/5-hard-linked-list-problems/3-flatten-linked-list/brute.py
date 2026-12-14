class Node:
    def __init__(self, data):
        self.next = None
        self.bottom = None
        self.data = data

def flatten(head):
    if head is None:
        return None

    items = []

    curr_head = head

    while curr_head is not None:
        curr_bottom = curr_head
        while curr_bottom is not None:
            items.append(curr_bottom.data)
            curr_bottom = curr_bottom.bottom
        curr_head = curr_head.next

    items.sort()

    new_head = None
    new_tail = None

    for data in items:
        new_node = Node(data)
        if new_head is None or new_tail is None:
            new_head = new_node
            new_tail = new_node
        else:
            new_tail.bottom = new_node
            new_tail = new_node

    return new_head