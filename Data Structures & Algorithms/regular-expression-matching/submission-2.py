class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        cache = {}

        def dfs(i, j):
            if i >= len(s) and j >= len(p):
                return True
            if (i, j) in cache:
                return cache[(i, j)]
            if j >= len(p):
                return False
            
            match = i < len(s) and (s[i] == p[j] or p[j] == ".")

            if (j+1 < len(p) and p[j+1] == "*"):
                val1 = dfs(i, j + 2) # Without using star 
                val2 = match and dfs(i+1, j) # Using the star
                cache[(i, j)] = val1 or val2
                return cache[(i, j)]
            if match:
                cache[(i,j)] = dfs(i+1, j+1)
                return cache[(i, j)]
            
            cache[(i, j)] = False
            return cache[(i, j)]
        
        return dfs(0, 0)
