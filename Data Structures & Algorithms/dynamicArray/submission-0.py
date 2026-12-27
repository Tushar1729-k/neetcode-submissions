class DynamicArray:
    
  def __init__(self, capacity: int):
    self.arr = [0] * capacity
    self.size = 0
    self.capacity = capacity

  def get(self, i: int) -> int:
    return self.arr[i]

  def set(self, i: int, n: int) -> None:
    self.arr[i] = n

  def pushback(self, n: int) -> None:
    if self.size == self.capacity:
      self.resize()
    
    self.set(self.size, n)
    self.size += 1

  def popback(self) -> int:
    last_elem = self.get(self.size-1)
    self.size -= 1
    return last_elem


  def resize(self) -> None:
    self.capacity *= 2
    doubled_arr = [0] * self.capacity
    for i in range(len(self.arr)):
      doubled_arr[i] = self.arr[i]
    self.arr = doubled_arr

  def getSize(self) -> int:
    return self.size
  
  def getCapacity(self) -> int:
    return self.capacity
