class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        newStr = set()
        left = 0
        right = 0
        max_length = 0

        while right<len(s):
            if s[right] not in newStr:
                newStr.add(s[right])
                max_length = max(max_length, right-left+1)
                right+=1
            else:
                while s[right] in newStr:
                    newStr.remove(s[left])
                    left+=1
        return max_length
            


            
