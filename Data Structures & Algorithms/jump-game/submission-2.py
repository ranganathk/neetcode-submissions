class Solution:
    def canJump(self, nums: List[int]) -> bool:
        cache = {}

        def dfs(i):
            if i >= len(nums) - 1:
                return True

            if nums[i] == 0:
                return False

            if i in cache:
                return cache[i]
            
            val = False

            for n in range(nums[i], 0, -1):
                val = val or dfs(i + n)
                if val:
                    cache[i] = True
                    return True
            
            cache[i] = False
            return False
        
        return dfs(0)