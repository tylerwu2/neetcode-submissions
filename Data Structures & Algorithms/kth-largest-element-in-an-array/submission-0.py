import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heapq.heapify(nums)
        polled = 0
        item = 0
        n = len(nums)
        while polled != n - k + 1:
            item = heapq.heappop(nums)
            polled += 1
        return item