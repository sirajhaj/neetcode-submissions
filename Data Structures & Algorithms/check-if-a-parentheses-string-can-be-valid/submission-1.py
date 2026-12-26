class Solution:
    def canBeValid(self, s: str, locked: str) -> bool:

        n = len(s)
        if n%2 == 1 :
            return False
        
        unlocked_l = 0
        unlocked_r = 0
        balance_l = 0
        balance_r = 0

        i,j = 0,n-1

        while i<n and j>-1:
            if s[i] == '(':
                balance_l +=1
            elif s[i] == ')':
                balance_l -=1
                if locked[i] == '0':
                    unlocked_l +=1
            
            if balance_l < 0 and unlocked_l>0 :
                balance_l +=2
                unlocked_l -=1
            elif balance_l < 0 :
                return False
            
            
            if s[j] == '(':
                balance_r -=1
                if locked[j] == '0':
                    unlocked_r +=1
            elif s[j] == ')':
                balance_r +=1
            
            if balance_r < 0 and unlocked_r>0 :
                balance_r +=2
                unlocked_r -=1
            elif balance_r < 0 :
                return False
            

            i+=1
            j-=1
        
        
        return True
        
