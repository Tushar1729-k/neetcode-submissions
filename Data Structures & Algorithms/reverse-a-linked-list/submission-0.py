# Definition for singly-linked list.
# class ListNode:
#   def __init__(self, val=0, next=None):
#     self.val = val
#     self.next = next

class Solution:
  def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
    if head == None:
      return None
    left_ptr = None
    right_ptr = head

    while right_ptr is not None:
      old_right_ptr = right_ptr
      right_ptr = right_ptr.next
      old_right_ptr.next = left_ptr
      left_ptr = old_right_ptr
      
    return left_ptr
