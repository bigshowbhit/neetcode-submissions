class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False

        my_dict1 = {}
        my_dict2 = {}

        for chr in s:
            if chr in my_dict1:
                my_dict1[chr] += 1
            else:
                my_dict1[chr] = 1
        for chr2 in t:
            if chr2 in my_dict2:
                my_dict2[chr2] += 1
            else:
                my_dict2[chr2] = 1

        return my_dict1 == my_dict2

        



