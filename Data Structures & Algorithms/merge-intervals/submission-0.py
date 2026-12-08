class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key = lambda i: i[0])
        
        res = [intervals[0]]

        for s,e in intervals[1:]:
            lastEnd = res[-1][1]
            if (s <= lastEnd):
                res[-1][1] = max(e, lastEnd)
            else:
                res.append([s, e])
        
        return res