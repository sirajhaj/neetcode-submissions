from collections import deque
class MyStack:

    def __init__(self):
        self.d = deque()
        

    def push(self, x: int) -> None:
        self.d.append(x)

    def pop(self) -> int:
        cnt = len(self.d)-1
        while cnt :
            temp = self.d.popleft()
            self.d.append(temp)
            cnt -=1
        return self.d.popleft()
        

    def top(self) -> int:
        temp = self.pop()
        self.d.append(temp)
        return temp
        

    def empty(self) -> bool:
        
        return len(self.d) == 0
        




# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()