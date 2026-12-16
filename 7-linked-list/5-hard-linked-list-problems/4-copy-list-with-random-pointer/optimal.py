class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None
        self.random: Node | None = None

def copyList(head:Node | None):
    if head is None:
        return head

    curr = head
    # Copy Nodes
    while curr is not None:
        new_node = Node(curr.data)
        nxt = curr.next

        curr.next = new_node
        new_node.next = nxt

        curr = curr.next.next

    # Random Pointers
    curr = head
    while curr is not None:
        if curr.random is not None:
            curr.next.random = curr.random.next
        
        curr = curr.next.next

    dummy = Node(-1)
    tail = dummy
    curr = head
    while curr is not None:
        nxt = curr.next
        
        # Join the copy node
        tail.next = nxt
        tail = tail.next

        # join the original nodes
        curr.next = nxt.next
        curr = curr.next
    
    tail.next = None

    return dummy.next
        