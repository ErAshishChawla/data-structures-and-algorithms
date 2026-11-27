class Node:
    def __init__(self, val):
        self.val = None
        self.next: Node | None = None


class SinglyLinkedList:
    def __init__(self):
        self.head: Node | None = None

    def __len__(self):
        if self.head is None:
            return 0

        idx = 0
        curr = self.head

        while curr.next is not None:
            curr = curr.next
            idx += 1

        return idx + 1

    def middle(self):
        if self.head is None:
            return

        last_idx = len(self) - 1
        middle_idx = last_idx // 2 if last_idx % 2 == 0 else (last_idx // 2) + 1

        curr = self.head

        for _ in range(0, middle_idx):
            curr = curr.next

        return curr
