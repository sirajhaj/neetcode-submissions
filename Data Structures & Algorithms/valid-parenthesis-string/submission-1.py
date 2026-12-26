class Solution:
    def checkValidString(self, s: str) -> bool:

        n = len(s)
        balance = 0
        stars = 0

        for p in s :
            if p == '(':
                balance +=1
            elif p == ')':
                balance -=1
            else :
                stars +=1
            

            if (balance+stars) < 0 :
                return False
        
        print(balance)
        balance = 0
        stars = 0

        for i in range(n-1,-1,-1):
            if s[i] == '(':
                balance -=1
            elif s[i] == ')':
                balance +=1
            else :
                stars +=1
            
            if (balance+stars) < 0 :
                return False
        
        return True
        