class Solution:
    def validPalindrome(self, s: str) -> bool:

        #skip left check rest 
        def is_pal(left: int, right: int) -> bool:
            while left < right:
                if s[left] != s[right]:
                    return False
                left += 1
                right -= 1
            return True

        left, right = 0, len(s) - 1
        while left < right:
            if s[left] != s[right]:
                return is_pal(left + 1, right) or is_pal(left, right - 1) #if either skip works after first fail then u good
            left += 1
            right -= 1
        return True