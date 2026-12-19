class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        s = s.lower()
        res =""

        for c in s:
            if c.isalnum():
                res=c+res

        return res == res[::-1]