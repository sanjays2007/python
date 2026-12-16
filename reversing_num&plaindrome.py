class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Negative numbers are never palindromes
        if x < 0:
            return False
            
        temp = x
        reversed_num = 0
        
        while temp > 0:
            d = temp % 10
            reversed_num = reversed_num * 10 + d
            temp = temp // 10
            
        return x == reversed_num