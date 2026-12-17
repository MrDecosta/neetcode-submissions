class Solution:
    def topKFrequent(self, nums: List[int], K: int) -> List[int]:
        from heapq import heappush,heappop
        freq=Counter(nums)
        pq=[]
        for k,v in freq.items():
            heappush(pq,(v,k))
            if len(pq)>K:
                heappop(pq)

        arr=[pq[i][1] for i in range(K)]
        return arr