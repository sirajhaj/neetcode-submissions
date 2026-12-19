class FreqStack:

    def __init__(self):
        self.stacks = {}
        self.cnt = {}
        self.maxFreq = 0
        

    def push(self, val: int) -> None:
        valCnt = 1 + self.cnt.get(val,0)
        self.cnt[val] = valCnt

        if valCnt > self.maxFreq :
            self.maxFreq = valCnt
            self.stacks[valCnt] = []
        self.stacks[valCnt].append(val)

    def pop(self) -> int:
        val = self.stacks[self.maxFreq].pop()
        self.cnt[val] -= 1
        if not self.stacks[self.maxFreq] :
            self.maxFreq -= 1
        
        return val
        
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()