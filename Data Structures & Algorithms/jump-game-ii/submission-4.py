class Solution:
    def jump(self, nums: List[int]) -> int:
        cache = {}

        def dfs(i):
            if i >= len(nums) - 1:
                return 0
            if i in cache:
                return cache[i]
            val = len(nums) + 1
            for n in range(nums[i], 0, -1):
                val = min(val, 1 + dfs(i+n))
            
            cache[i] = val
            return val
        
        return dfs(0)
                