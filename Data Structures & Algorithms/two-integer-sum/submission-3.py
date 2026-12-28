class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_map = {}

        for i in range(len(nums)):
            if num_map.get(target - nums[i], -1) != -1:
                return [num_map[target - nums[i]], i]
            num_map[nums[i]] = i