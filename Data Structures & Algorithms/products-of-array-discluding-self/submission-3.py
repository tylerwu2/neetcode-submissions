class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = [0] * len(nums)

        zeros = 0
        zero_idx = -1
        prod = 1
        for i in range(len(nums)):
            if nums[i] == 0:
                zeros += 1
                zero_idx = i
            else:
                prod *= nums[i]

        if zeros >= 2:
            return ans
        elif zeros == 1:
            ans[zero_idx] = prod
        else:
            for i in range(len(nums)):
                if i != zero_idx:
                    ans[i] = prod // nums[i]
        return ans
    

            