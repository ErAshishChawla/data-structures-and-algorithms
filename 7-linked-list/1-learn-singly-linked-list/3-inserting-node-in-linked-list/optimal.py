class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def insertAtEnd(self, head, x):
    #code here
    new_node = Node(x)
    if head is None:
        head = new_node
        return head
        
    curr = head
    while curr.next is not None:
        curr = curr.next
        
    curr.next = new_node
    
    return head