class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        # As I have to find contiguous substring then I will use the 2 pointers - sliding window. Both pointers would start from 0 and then increase one pointer and simultaneously check if its int he hash 
        # if its not then add it and increase the pointer and if it is that means its a duplicate so we make a loop with condition - until s[right] is in set
        # delete that element using the left pointer from the set and increase the left pointer and we do that to clear the path to duplicate element.

        new_set = set()
        i = 0
        j = 0
        max_length = 0

        while j<len(s):
            if s[j] not in new_set:
                new_set.add(s[j])
                max_length = max(max_length, j-i+1)
                j+=1
            else:
                while s[j] in new_set:
                    new_set.remove(s[i])
                    i+=1
        return max_length





        # newStr = set()
        # left = 0
        # right = 0
        # max_length = 0

        # while right<len(s):
        #     if s[right] not in newStr:
        #         newStr.add(s[right])
        #         max_length = max(max_length, right-left+1)
        #         right+=1
        #     else:
        #         while s[right] in newStr:
        #             newStr.remove(s[left])
        #             left+=1
        # return max_length
            


            
