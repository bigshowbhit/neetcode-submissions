class Solution:
    def isPalindrome(self, s: str) -> bool:

        i = 0
        another_string = ""

        for ch in s:
            if ch.isalnum():
                another_string += ch.lower()
                
        another_s = another_string.lower()
        
        ptr1 = 0
        ptr2 = len(another_s) - 1

        while ptr1 < ptr2:
            if another_s[ptr1] != another_s[ptr2]:
                return False
            ptr1 += 1
            ptr2 -= 1

        return True
            

        