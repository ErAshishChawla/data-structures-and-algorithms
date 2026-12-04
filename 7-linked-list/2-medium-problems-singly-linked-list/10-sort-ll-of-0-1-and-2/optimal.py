class Node:
    def __init__(self, data):
        self.data = data
        self.next: Node | None = None

def sort(head:Node | None):
    if head is None:
        return head

    # 6 Pointers to track start and end of each section
    h0: Node | None = None
    t0: Node | None = None

    h1: Node | None = None
    t1: Node | None = None
    
    h2: Node | None = None
    t2: Node | None = None

    # Looping to get the elements into the sections they belong to
    curr = head
    while curr is not None:
        next = curr.next

        if curr.data == 0:
            if h0 is None or t0 is None:
                h0 = curr
                t0 = curr
            else:
                t0.next = curr
                t0 = curr
        
        elif curr.data == 1:
            if h1 is None or t1 is None:
                h1 = curr
                t1 = curr
            else:
                t1.next = curr
                t1 = curr

        else:
            if h2 is None or t2 is None:
                h2 = curr
                t2 = curr
            else:
                t2.next = curr
                t2 = curr

        curr.next = None
        curr = next

    zero = True
    one = True
    two = True

    if h0 == None or t0 == None:
        zero = False
    if h1 == None or t1 == None:
        one = False
    if h2 == None or t2 == None:
        two = False

    if not zero and not one and not two:
        return head

    if zero:
        head = h0
        if one and not two:
            t0.next = h1
        elif not one and two:
            t0.next = h2
        elif one and two:
            t0.next = h1
            t1.next = h2

    elif not zero and one:
        head = h1
        if two:
            t1.next = h2
    else: 
        head = h2

    return head

sort(Node(0))