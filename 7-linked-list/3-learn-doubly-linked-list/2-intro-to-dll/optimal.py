class Node:
    def __init__(self, data):
        self.next = None
        self.prev = None
        self.data = data

def createDLL(arr):
    head = None
    tail = None

    for data in arr:
        new_node = Node(data)

        if head is None or tail is None:
            head = new_node
            tail = new_node
            continue

        tail.next = new_node
        new_node.prev = tail
        tail = new_node

    return head