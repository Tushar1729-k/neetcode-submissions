# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
  def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
    if list1 == None and list2 == None:
      return None
    elif list1 == None:
      return list2
    elif list2 == None:
      return list1

    list1ptr = list1
    list2ptr = list2
    mergedHead = None
    mergedHeadPtr = mergedHead
    while list1ptr is not None and list2ptr is not None:
      if list1ptr.val <= list2ptr.val:
        if not mergedHead: 
          mergedHead = list1ptr
          mergedHeadPtr = list1ptr
        else:
          mergedHeadPtr.next = list1ptr
          mergedHeadPtr = mergedHeadPtr.next
        list1ptr = list1ptr.next
      else:
        if not mergedHead:
          mergedHead = list2ptr
          mergedHeadPtr = list2ptr
        else:
          mergedHeadPtr.next = list2ptr
          mergedHeadPtr = mergedHeadPtr.next
        list2ptr = list2ptr.next

    if list1ptr:
      mergedHeadPtr.next = list1ptr
    if list2ptr:
      mergedHeadPtr.next = list2ptr

    return mergedHead
    


      

        