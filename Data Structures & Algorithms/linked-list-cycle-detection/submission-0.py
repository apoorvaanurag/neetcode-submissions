# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        true_set = [False] * 1000
        ind = 0

        curr = head
        visited = set()
        # loop ending conditions
        # 1. no LL loop exists - normal tail exit
        # 2. LL loop exists - return exit

        while curr:

            if curr in visited:
                return True
            else:
                visited.add(curr)
            curr = curr.next

        return False

        