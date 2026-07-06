class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        anagrams = {}

        for index,value in enumerate(strs):
            sorted_element = sorted(value)
            key = "".join(sorted_element)

            if key not in anagrams:
                anagrams[key] = []
                anagrams[key].append(value)
            else:    
                anagrams[key].append(value)

        return list(anagrams.values())

            