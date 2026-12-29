class BrowserHistory:

  def __init__(self, homepage: str):
    self.homepage = homepage
    self.curr_page = homepage
    self.back_history = list()
    self.fwd_history = list()

  def visit(self, url: str) -> None:
    self.fwd_history.clear()
    self.back_history.append(self.curr_page)
    self.curr_page = url

  def back(self, steps: int) -> str:
    back_page = None
    back_steps = min(len(self.back_history), steps)
    if back_steps == 0:
      return self.curr_page
    while back_steps:
      self.fwd_history.append(self.curr_page)
      back_page = self.back_history.pop()
      self.curr_page = back_page
      back_steps -= 1
    
    print('fwd_history = ' + str(self.fwd_history))
    return back_page

  def forward(self, steps: int) -> str:
    fwd_page = None
    fwd_steps = min(len(self.fwd_history), steps)
    if fwd_steps == 0:
      return self.curr_page
    while fwd_steps:
      self.back_history.append(self.curr_page)
      fwd_page = self.fwd_history.pop()
      self.curr_page = fwd_page
      fwd_steps -= 1

    return fwd_page


# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)