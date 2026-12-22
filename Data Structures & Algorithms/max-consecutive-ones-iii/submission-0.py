class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:

        n = len(nums)

        if n <= k :
            return n
        s = 0
        curSum = 0
        maxlen = 0

        for i in range(n) :
            curSum += nums[i]

            while (i-s+1-curSum) > k :
                curSum -= nums[s]
                s+=1
            if (i-s+1) > maxlen :
                maxlen = i-s+1

        return maxlen








        