class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        arr_sum = max(nums)
        pre_sum = 0
        for i in range(len(nums)):
            if (pre_sum + nums[i] > 0):
                pre_sum += nums[i]
                if (pre_sum > arr_sum):
                    arr_sum = pre_sum
            else:
                pre_sum = 0
        
        return arr_sum