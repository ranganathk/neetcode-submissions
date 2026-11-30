class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        arr_sum = max(nums)
        cur_sum = 0
        for i in range(len(nums)):
            if (cur_sum + nums[i] > 0):
                cur_sum += nums[i]
                if (cur_sum > arr_sum):
                    arr_sum = cur_sum
            else:
                cur_sum = 0
        
        return arr_sum