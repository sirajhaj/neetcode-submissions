class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        longest = 0
        num_set = set(nums)
        
        for num in num_set :
            length = 1
            if num-1 not in num_set :
                cur = num
                while cur+length in num_set :
                    length +=1
            longest = max(longest,length)
        
        return longest



        