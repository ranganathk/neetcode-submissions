class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        carry = (digits[-1] == 9)

        if not carry:
            digits[-1] += 1
            return digits

        for i in range(len(digits) - 1, -1, -1): 
            if (carry and digits[i] != 9):
                digits[i] += 1
                carry = False
            if (carry and digits[i] == 9):
                digits[i] = 0
                carry = True            
        
        if carry:
            return [1] + digits
        else:
            return digits

            
         