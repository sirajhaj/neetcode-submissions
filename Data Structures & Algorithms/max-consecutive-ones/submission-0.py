class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        
        maxlen = 0
        curlen = 0
        
        for num in nums :
            if num == 0 :
                curlen = 0
            else :
                curlen += 1
            
            if curlen > maxlen :
                maxlen = curlen
        
        return maxlen