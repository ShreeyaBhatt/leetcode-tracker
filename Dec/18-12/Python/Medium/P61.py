class Solution:
    def rotateRight(self, head, k):
        if head is None or head.next is None:
            return head

        length = 1
        temp = head

        # Calculate length and find last node
        while temp.next:
            length += 1
            temp = temp.next

        # Reduce k to the required range
        k = k % length

        if k == 0:
            return head

        # Make the list circular
        temp.next = head

        # Find the new last node
        steps = length - k

        while steps > 0:
            temp = temp.next
            steps -= 1

        # Update head and break the circle
        head = temp.next
        temp.next = None

        return head