class Solution:
    def isValid(self, s: str) -> bool:
        n = len(s)
        if n%2 == 1:
            return False
        
        balance1 = 0
        balance2 = 0
        balance3 = 0

        last_open = []

        for p in s :
            if p == '(':
                last_open.append(1)
                balance1 +=1
            elif p == ')':
                if last_open and last_open.pop() != 1 :
                    return False
                balance1 -=1
            elif p == '{':
                last_open.append(2)
                balance2 +=1
            elif p == '}':
                if last_open and last_open.pop() != 2 :
                    return False
                balance2 -=1
            elif p == '[':
                last_open.append(3)
                balance3 +=1
            elif p == ']':
                if last_open and last_open.pop() != 3 :
                    return False
                balance3 -=1
            
            if balance1 < 0 or balance2 < 0 or balance3 < 0 :
                return False
        
        
        return balance1 == 0 and balance2 == 0 and balance3 == 0
        