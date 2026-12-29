class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        res = []
        count = Counter(nums)
        buckets = [[] for _ in range(n+1)]

        for i in count :
            buckets[count[i]].append(i)
        
        for j in range(n,-1,-1):
            l= len(buckets[j])-1
            while k > 0 and l>-1 :
                res.append(buckets[j][l])
                l-=1
                k-=1
            if k == 0 :
                break
        
        return res
        