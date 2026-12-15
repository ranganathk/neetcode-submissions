class Solution:
    def myPow(self, x: float, n: int) -> float:
        def dfs(i):
            if (i == 0):
                return 1
            if (i == 1):
                return x

            val = dfs(i//2)
            if i % 2:
                return x * val * val
            else:
                return val * val
        
        if (x == 0):
            return 0
        if (n > 0):
            return dfs(n)
        else:
            return 1 / dfs(-n)
