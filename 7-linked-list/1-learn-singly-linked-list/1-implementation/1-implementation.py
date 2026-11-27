class Node:
    def __init__(self, val):
        self.val = val
        self.next: Node | None = None

class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None

    def __str__(self):
        if self.head is None:
            return "Linked list is empty"

        res = []
        curr = self.head

        while curr is not None:
            res = res.append(curr.val)
            curr = curr.next

        return res

    def append(self, val):
        if self.head is None:
            self.head = Node(val)
            return

        curr = self.head

        # Find the last node
        while curr.next is not None:
            curr = curr.next

        curr.next = Node(val)

    def insert(self, idx, val):
        if idx < 0:
            raise IndexError("Index out of bounds")

        new_node = Node(val)

        if idx == 0:
            new_node.next = self.head
            self.head = new_node
            return
        
        if self.head is None:
            raise IndexError("Index out of bounds")

        curr = self.head
        curr_idx = 0
        stop_idx = idx - 1
        # Every iteration you run you increase your index
        # So curr<stop because if this is true the next value will be stop and
        # you dont want to increase further

        # You also cannot go beyond last element, so another 
        # Check should be stopping at last element
        while curr_idx < stop_idx and curr.next is not None:
            curr = curr.next
            curr_idx += 1

        if curr_idx != stop_idx:
            raise IndexError("Index out of bounds")

        new_node.next = curr.next
        curr.next = new_node

    def delete(self, val):
        if self.head is None:
            raise ValueError("Value not found in list")

        # If value deleteing is the head
        if self.head.val == val:
            self.head = self.head.next
            return

        prev = None
        curr = self.head

        # In one iteration check if curr pointer points to val
        # It could be possible you never find val and your curr reaches last element
        while curr.val != val and curr.next is not None:
            prev = curr
            curr = curr.next

        if curr.val != val:
            raise ValueError("Value not found in list")
        
        prev.next = curr.next

        


    

