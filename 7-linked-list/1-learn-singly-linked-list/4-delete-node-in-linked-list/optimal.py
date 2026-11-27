class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

def deleteNode(node: ListNode):
    '''
    We are given a node to delete and this is not the
    last node, so we have to copy the contents

    curr.val = curr.next.val

    detach the last node
    '''

    curr = node
    prev = None
    while curr.next is not None:
        curr.val = curr.next.val
        prev = curr
        curr=curr.next

    prev.next = None