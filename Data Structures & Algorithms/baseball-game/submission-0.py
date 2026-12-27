class Solution:
  def calPoints(self, operations: List[str]) -> int:
    record_stack = list()

    for i in range(len(operations)):
      op = operations[i]
      if self.isInteger(op):
        operations[i] = int(op)
        op = operations[i]
        record_stack.append(op)
      elif op == "+":
        record_stack.append(record_stack[-1] + record_stack[-2])
      elif op == "C":
        record_stack.pop()
      elif op == "D":
        record_stack.append(record_stack[-1] * 2)
      
    return sum(record_stack)

  def isInteger(self, s: str) -> bool:
    try:
      int(s)
      return True
    except ValueError:
      return False
