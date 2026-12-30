# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = fast = head

        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next

        second_half = slow.next
        slow.next = None
        first_half = head

        curr=second_half
        prev = None
        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt

        second_half = prev
        p1 = first_half
        p2 = second_half

        while p1 and p2:
            nxt1 = p1.next
            nxt2 = p2.next

            p1.next = p2
            p2.next = nxt1

            p1 = nxt1
            p2 = nxt2
            


        