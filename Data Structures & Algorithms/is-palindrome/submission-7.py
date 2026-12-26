class Solution:
    def isPalindrome(self, s: str) -> bool:
        clean_str = ""
        
        for char in s.lower():
            if char.isascii() and char.isalnum():
                clean_str += char
        
        left, right=0 , len(clean_str) - 1
        while left <= right:
            if clean_str[left] == clean_str[right]:
                left += 1
                right -= 1
            else:
                return False
        
        return True