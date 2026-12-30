class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use hashmap to keep track of frequency
        count = {}
        freq = [[] for _ in range(len(nums) + 1)]

        for i in range(len(nums)):
            num = nums[i]
            count[num] = count.get(num, 0) + 1

        for n in count.keys():
            freq[count[n]].append(n)

        ans = []
        for j in range(len(nums), -1, -1):
            if len(freq[j]) > 0:
                for num in freq[j]:
                    if len(ans) < k:
                        ans.append(num)
                    else:
                        return ans
        return ans
        
