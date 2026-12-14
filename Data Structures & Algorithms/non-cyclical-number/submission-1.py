class Solution:    
    def isHappy(self, n: int) -> bool:
        result_set = set()

        def dfs(i: int):
            if (i == 1):
                return True
            
            res = 0
            while (i > 0):
                rem = i % 10
                res += rem ** 2
                i = i // 10
            
            if res in result_set:
                return False
            
            result_set.add(res)
            return dfs(res)
        
        return dfs(n)
        