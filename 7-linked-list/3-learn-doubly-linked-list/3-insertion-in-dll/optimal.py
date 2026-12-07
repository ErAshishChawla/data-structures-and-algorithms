class Node:
    def __init__(self, data):
        self.next = None
        self.prev = None
        self.data = data

def insertAfterPos(head, index, data):
    new_node = Node(data)
    
    # Walk p steps to reach the node at index p
    curr = head
    for _ in range(index):
        curr = curr.next
        
    # Insert new_node after curr
    nxt = curr.next
    curr.next = new_node
    new_node.prev = curr
    new_node.next = nxt
    if nxt is not None:
        nxt.prev = new_node
        
    return head
