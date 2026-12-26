import heapq

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = {}
        max_pq = []
        ans = []
        for num in nums:
            if num not in count:
                count[num] = 0
            count[num] += 1
        for num in count:
            heapq.heappush(max_pq, (-count[num], num))
        for i in range (k):
            freq, num = heapq.heappop(max_pq) 
            ans.append(num)
        return ans