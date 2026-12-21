class Solution:
    def numDecodings(self, s: str) -> int:

        n = len(s)
        if s[0] == '0':
            return 0
        elif n == 1 :
            return 1

        dp = [0]*n
        dp[0] = 1
        if s[1] != '0':
            dp[1] += 1
        
        digit1 = ord(s[0])-ord('1')+1
        digit2 = ord(s[1])-ord('1')+1
        
        if digit1*10 +digit2 <= 26 :
            dp[1] += 1  
        
        for i in range(2,n):
            digit1 = ord(s[i-1])-ord('1')+1
            digit2 = ord(s[i])-ord('1')+1
            num_2digit = digit1*10 +digit2
            if s[i] != '0' :
                dp[i] += dp[i-1]
            if s[i-1] != '0' and num_2digit <= 26 :
                dp[i] += dp[i-2]
        return dp[n-1]
            
            


        