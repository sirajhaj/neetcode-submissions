class FreqStack:

    def __init__(self):
        self.stack = []
        self.mostFreq = []
        self.counter = {}
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        if val not in self.counter :
            self.counter[val] = 0
        self.counter[val] += 1
        if not self.mostFreq or (self.counter[self.mostFreq[-1]] <= self.counter[val]):
            self.mostFreq.append(val)
        else :
            self.mostFreq.append(self.mostFreq[-1])

    def pop(self) -> int:
        val = self.mostFreq.pop()
        temp = []

        while self.stack[-1] != val :
            x = self.stack.pop()
            self.counter[x] -= 1
            self.mostFreq.pop()
            temp.append(x)
        
        self.counter[self.stack.pop()] -= 1
        while temp :
            self.push(temp.pop())
        
        return val
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()