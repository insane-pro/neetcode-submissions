class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap=[]
        for num in nums:
            heapq.heappush(heap,-num)
        a=0
        for _ in range(k):
            a=heapq.heappop(heap)
        return -a        