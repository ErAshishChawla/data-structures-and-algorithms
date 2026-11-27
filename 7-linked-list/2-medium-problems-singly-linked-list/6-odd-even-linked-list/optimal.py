class Node:
    def __init__(self, val):
        self.next: Node | None = None
        self.val = val

def oddEvenLinkedList(head: Node | None):
    if head == None:
        return

    count = 1
    prev: Node | None = None
    curr: Node | None = head

    even_head: Node | None = None
    even_tail: Node | None = None
    
    while curr != None:
        if count % 2 != 0:
            prev = curr
            curr = curr.next
            count += 1
            continue

        if even_head == None or even_tail == None:
            even_head = curr
            even_tail = curr
        else:
            even_tail.next = curr
            even_tail = curr

        # Delete Node
        prev.next = curr.next
        curr = curr.next

        #Cleanup
        even_tail.next = None

        count += 1

    prev.next = even_head
    return head

    