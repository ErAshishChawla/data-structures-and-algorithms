class Node:
    def __init__(self, data):
        self.next: Node | None = None
        self.data = data

def reverseKGroup(head: Node | None, k: int):
    if head is None:
        return head

    if k <= 1:
        return head

    start: Node | None = head
    end: Node | None = head
    prev_end: Node | None = None

    dist = 0
    
    while end is not None:
        if dist != k - 1:
            end = end.next
            dist += 1
        else:
            prev = prev_end
            curr = start

            while prev != end:
                nxt = curr.next
                curr.next = prev
                prev = curr
                curr = nxt

            if prev_end is None:
                head = end
            else:
                prev_end.next = end

            start.next = curr
            prev_end = start
            start = curr
            end = start
            dist=0

    return head

