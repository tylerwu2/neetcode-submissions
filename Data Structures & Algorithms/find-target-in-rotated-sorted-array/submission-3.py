class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # left = 0
        # right = len(nums) - 1
        # # find the start of the sorted array
        # while left < right:
        #     mid = (left + right - 1) // 2

        #     if nums[mid] < nums[right]:
        #         right = mid
        #     else:
        #         left = mid + 1
        
        # # left holds the start of the sorted array
        # l = left
        # r = (left - 1) % len(nums)
        # while l < r:
        #     mid = (l + r - 1) % len(nums)
        #     if nums[mid] == target:
        #         return mid
        #     elif nums[mid] > target:
        #         r = (mid - 1) % len(nums)
        #     else:
        #         l = (mid + 1) % len(nums)
        # if nums[l] == target:
        #     return l
        # else:
        #     return -1

        l = 0
        r = len(nums) - 1

        while l <= r:
            m = (l + r) // 2
            if target == nums[m]:
                return m
            
            if nums[l] <= nums[m]:
                if target > nums[m] or target < nums[l]:
                    l = m + 1
                else:
                    r = m - 1
            else:
                if target < nums[m] or target > nums[r]:
                    r = m - 1
                else:
                    l = m + 1
        return -1



