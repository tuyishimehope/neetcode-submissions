class Solution:
    def isPalindrome(self, s: str) -> bool:
        left, right= 0, len(s) - 1
        # print(s[right].isalnum())
        while left < right:
            print(s[left])
            print(s[right])
            print("______")
            # print(s[left].isspace())
            if s[left].isalnum() == False  or s[left].isspace():
                left += 1
                continue
            if  s[right].isalnum() == False or s[right].isspace():
                right -= 1
                continue
            if s[left].lower() == s[right].lower():
                left += 1
                right -= 1
            else:
                # print(s[left])
                # print(s[right])
                return False
        
        return True