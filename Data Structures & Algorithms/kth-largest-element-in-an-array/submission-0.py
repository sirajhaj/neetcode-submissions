class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        minHeap = []

        for num in nums :
            if len(minHeap) < k :
                heapq.heappush(minHeap,num)
            elif minHeap[0]<num :
                heapq.heappop(minHeap)
                heapq.heappush(minHeap,num)
        
        return minHeap[0]
        