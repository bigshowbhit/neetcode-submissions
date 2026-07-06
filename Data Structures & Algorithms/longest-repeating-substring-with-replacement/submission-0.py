class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        #whenever there is contigiuous substrings or sequence then always slididng window gets used
        left = 0
        right = 0
        max_freq = 0
        max_length = 0
        window_size = 0
        my_dict = {}

        while right<len(s):

            if s[right] not in my_dict:
                my_dict[s[right]] = 1
            else:
                my_dict[s[right]]+=1
            max_freq = max(my_dict.values())

            while ((right-left)+1) - max_freq > k:   #shrink from left
                my_dict[s[left]]-=1
                left+=1
            max_length = max(max_length, (right-left)+1)
            right+=1

        return max_length


