class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:

        l , r = min(nums),max(nums)
        n = len(nums)
        res = 0

        while l <= r :
            mid = (l+r)//2
            i = 0 
            count = 0
            while i < n :
                if nums[i] <= mid :
                    i+=2
                    count+=1
                else :
                    i+=1
                if count == k :
                    break
            
            if count == k :
                res = mid
                r = mid-1
            else :
                l = mid+1
        return res



    