class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        num_freq = {}

        for num in nums:
            if num in num_freq:
                return True
            else:
                num_freq[num] = 1
        return False