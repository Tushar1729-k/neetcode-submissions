class ListNode:
  def __init__(self, val=0, next=None):
    self.val = val
    self.next = next 

class LinkedList:
  
  def __init__(self):
    self.head = None
  
  def get(self, index: int) -> int:
    list_ptr = self.head
    while list_ptr is not None and index != 0:
      list_ptr = list_ptr.next
      index -= 1

    if list_ptr is None or index != 0 :
      return -1
    else:
      return list_ptr.val

  def insertHead(self, val: int) -> None:
    new_head = ListNode(val, self.head)
    self.head = new_head

  def insertTail(self, val: int) -> None:
    list_ptr = self.head
    if not self.head:
      self.head = ListNode(val)
      return
    while list_ptr.next is not None:
      list_ptr = list_ptr.next
    list_ptr.next = ListNode(val)

  def remove(self, index: int) -> bool:
    if not self.head:
      return False
    if index == 0:
      self.head = self.head.next
      return True

    list_ptr = self.head
    while list_ptr.next is not None and index != 1:
      list_ptr = list_ptr.next
      index -= 1
    if list_ptr.next and index == 1:
      list_ptr.next = list_ptr.next.next
      return True
    
    return False

  def getValues(self) -> List[int]:
    values = []
    list_ptr = self.head
    while list_ptr is not None:
      values.append(list_ptr.val)
      list_ptr = list_ptr.next
    
    return values



