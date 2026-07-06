class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        sorted_nums = sorted(nums)
        my_dict = {}

        for num in sorted_nums:
            
            if num not in my_dict:
                my_dict[num] = 1
            else:
                my_dict[num] += 1

        sorted_elements = sorted( my_dict, key=lambda x: my_dict[x] , reverse = True)

        return list(sorted_elements[:k])