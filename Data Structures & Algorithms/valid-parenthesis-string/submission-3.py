class Solution:
    def checkValidString(self, s: str) -> bool:

        n = len(s)
        balance_l = 0
        balance_r = 0
        stars_l = 0
        stars_r = 0

        i,j = 0,n-1

        while i<n and j>-1:
            if s[i] == '(':
                balance_l +=1
            elif s[i] == ')':
                balance_l -=1
            else :
                stars_l +=1
            if (balance_l+stars_l) < 0 :
                return False
            
            if s[j] == '(':
                balance_r -=1
            elif s[j] == ')':
                balance_r +=1
            else :
                stars_r +=1
            
            if (balance_r+stars_r) < 0 :
                return False

            i+=1
            j-=1
        
        return True
        