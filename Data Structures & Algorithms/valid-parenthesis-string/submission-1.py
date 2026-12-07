class Solution:
    def checkValidString(self, s: str) -> bool:
        left_max = 0
        left_min = 0

        for i in range(len(s)):
            if s[i] == "(":
                left_max += 1
                left_min += 1
            elif s[i] == ")":
                left_min -= 1
                left_max -= 1
            else:
                left_max += 1
                left_min -= 1
            if (left_max < 0):
                return False
            if (left_min < 0): # s = (*)(
                left_min = 0
        
        return left_min == 0