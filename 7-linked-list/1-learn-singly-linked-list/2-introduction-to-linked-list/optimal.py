class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

def arrayToList(arr:list[int]) -> Node:
    head = None
    curr = None
    
    for data in arr:
        if head is None:
            head = Node(data)
            curr = head
        else:
            curr.next = Node(data)
            curr = curr.next
            
    return head