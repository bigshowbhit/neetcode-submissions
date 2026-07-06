class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        if not nums:
            return 0
        
        new_nums = sorted(set(nums))
        max_length = 1
        current_length = 1

        for i in range(1,len(new_nums)):
            if(new_nums[i] == new_nums[i-1] + 1):
                current_length += 1
            else:
                current_length = 1
            
            max_length = max(max_length, current_length)
            
        return max_length

