class Solution:
    def numDecodings(self, s: str) -> int:

        n = len(s)

        memo = {}

        def rec(i) :
            if i in memo :
                return memo[i]
            if i >= n :
                memo[i] = 1
                return 1
            elif  s[i] == '0' :
                memo[i] = 0
                return 0
            elif i == n-1 :
                memo[i] = 1
                return 1
            
            digit1 = ord(s[i])-ord('1')+1
            digit2 = ord(s[i+1])-ord('1')+1
            num_2digit = digit1*10 +digit2
            
            if num_2digit > 26 :
                memo[i] = rec(i+1)
                return memo[i]
            
            memo[i] = rec(i+2) + rec(i+1)
            return memo[i]
        
        return rec(0)
            
            


        