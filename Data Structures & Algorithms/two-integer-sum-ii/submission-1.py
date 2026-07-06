class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # my_dict = {}

        # for i, num in enumerate(numbers):
        #     comp = target - num

        #     if comp in my_dict:
        #         return [my_dict[comp]+1, i+1]
        #     else:
        #         my_dict[num] = i

        leftPtr = 0
        rightPtr = len(numbers) - 1

        while leftPtr<rightPtr:
            if(numbers[leftPtr] + numbers[rightPtr] == target):
                return [leftPtr+1, rightPtr+1]
            elif((numbers[leftPtr] + numbers[rightPtr]) < target):
                leftPtr += 1
            else:
                rightPtr -= 1 
                
        