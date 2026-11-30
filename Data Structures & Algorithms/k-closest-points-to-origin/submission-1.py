class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        for idx,num in enumerate(points):
            diff=num[0]**2+num[1]**2
            heapq.heappush(heap,(diff,[num[0],num[1]]))
        ret=[]
        for _ in range(k):
            x,y=heapq.heappop(heap)
            ret.append(y)
        return ret
        
