class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_Occ = defaultdict(int)
        for i in range(len(s)):
            last_Occ[s[i]] = i
        
        size = 0
        end = 0
        res = []

        for i in range(len(s)):
            char = s[i]
            size += 1
            val = last_Occ[s[i]]
            if (val > end):
                end = val
            if (i == end):
                res.append(size)
                size = 0
        return res
        