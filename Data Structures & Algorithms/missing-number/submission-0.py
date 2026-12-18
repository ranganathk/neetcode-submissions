class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        res = 0

        for n in nums:
            res += n
        
        return (len(nums)) * (len(nums) + 1) // 2 - res