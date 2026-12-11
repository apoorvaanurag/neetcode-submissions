class Solution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev

    def reorderList(self, head):

        if not head or not head.next:
            return

        # Find midpoint
        fast = slow = head

        while fast and fast.next:
            fast = fast.next.next
            slow = slow.next

        # Split linked list
        second_half = slow.next
        slow.next = None

        # Reverse second half
        second_half = self.reverseList(second_half)

        # Merge
        first_half = head

        while second_half:
            temp1 = first_half.next
            temp2 = second_half.next

            first_half.next = second_half
            second_half.next = temp1

            first_half = temp1
            second_half = temp2
            