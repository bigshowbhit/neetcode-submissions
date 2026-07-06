class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        my_dict = {}

        for i, num in enumerate(numbers):
            comp = target - num

            if comp in my_dict:
                return [my_dict[comp]+1, i+1]
            else:
                my_dict[num] = i
        