class Solution:
  def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
    num_student0s = 0
    num_student1s = 0
    for s in students:
      if s == 0:
        num_student0s += 1
      else:
        num_student1s += 1

    while not self.isDeadlock(sandwiches, num_student0s, num_student1s):
      # happy path
      if students[0] == sandwiches[0]:
        pref = students.pop(0)
        sandwiches.pop(0)
        if pref == 0:
          num_student0s -= 1
        else:
          num_student1s -= 1
      else:
        students.append(students.pop(0))

    return len(students)
  
  def isDeadlock(self, sandwiches, num_student0s, num_student1s):
    deadlock = False
    if not sandwiches:
      return True
    if sandwiches[0] == 0 and num_student0s == 0:
      deadlock = True
    elif sandwiches[0] == 1 and num_student1s == 0:
      deadlock = True
    
    return deadlock