/**
 * Definition for singly-linked list.
 * class ListNode {
 *     constructor(val = 0, next = null) {
 *         this.val = val;
 *         this.next = next;
 *     }
 * }
 */

class Solution {
    /**
     * @param {ListNode} head
     * @return {ListNode}
     */
    reverseList(head: ListNode | null): ListNode | null {
        let prev: ListNode = null;
        let curr: ListNode = head;

        while (curr != null) {
            let nxt: ListNode = curr.next;
            curr.next = prev;
            prev = curr;
            curr = nxt; 
        } 

        return prev;
    }
}
