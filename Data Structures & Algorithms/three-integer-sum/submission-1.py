class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        my_list = []
        new_nums = sorted(nums)
        for num in range(len(new_nums)):

            if num>0 and new_nums[num]==new_nums[num-1]:    # to skip the duplicates in the outer loop
                continue

            left = num+1
            right = len(new_nums) - 1
            while left<right:
                sum = new_nums[num]+new_nums[left]+new_nums[right]
                if sum==0:
                    my_list.append([new_nums[num], new_nums[left], new_nums[right]])
                    while left<right and new_nums[left]==new_nums[left+1]:
                        left+=1
                    while left<right and new_nums[right]==new_nums[right-1]:
                        right-=1
                    left+=1
                    right-=1
                elif sum<0:
                    left+=1
                else:
                    right-=1
        return my_list

                    






    #     my_list = []
    #     i=0
    #     while i<len(nums):
    #         j=i+1
    #         while j<len(nums):
    #             k = j+1
    #             while k<len(nums):
    #                 if nums[k]+nums[j]+nums[i]==0:
    #                     sorted_list = sorted([nums[i],nums[j],nums[k]])
    #                     if sorted_list not in my_list:
    #                         my_list.append(sorted_list)
    #                     k+=1
    #                 else:
    #                     k += 1
    #             j += 1
    #         i += 1
    #     return my_list
