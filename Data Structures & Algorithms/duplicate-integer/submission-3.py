class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # num_freq = {}

        # for num in nums:
        #     if num in num_freq:
        #         return True
        #     else:
        #         num_freq[num] = 1
        # return False
        seen = set()

        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False