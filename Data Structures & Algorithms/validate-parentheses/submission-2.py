class Solution:
  def isValid(self, s: str) -> bool:
    paren_stack = list()

    opening_parens = ['(', '[', '{']    
    closing_parens = [')', ']', '}']
    matching_paren = {'(': ')', '[': ']', '{': '}'}

    for paren in s:
      if paren in opening_parens:
        paren_stack.append(paren)
      else:
        if paren_stack:
          if paren != matching_paren[paren_stack.pop()]:
            return False
        else:
          return False 
    
    return len(paren_stack) == 0

