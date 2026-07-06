class Solution:
    def trap(self, height: List[int]) -> int:

        #by two pointers technique - have 2 pointers one from left and one from end and have 2 conditions - if height[left]<height[right] and else height[right]<height[left]
        # As the limiting factor to hold water is the smallest bar so we check these cconditions and move inward the smallest pointer

        left = 0
        right = len(height) - 1
        left_max = 0
        right_max = 0
        total_water = 0

        while left<right:

            if height[left]<height[right]:
                if height[left]>left_max:
                    left_max = height[left]
                    left+=1
                else:
                    total_water = total_water + left_max - height[left]
                    left += 1
            
            else: # that is height[right]<height[left]
                if height[right]>right_max:
                    right_max = height[right]
                    right -= 1
                else:
                    total_water = total_water + right_max - height[right]
                    right -= 1
        return total_water











            # left = 0
            # right = len(height) - 1
            # left_max = 0
            # right_max = 0
            # total_water = 0

            # while left < right:
            #     if height[left] < height[right]:
            #         if height[left] >= left_max:
            #             left_max = height[left]
            #             left += 1
            #         else:
            #             total_water = total_water + left_max - height[left]
            #             left+=1

            #     else: # that means height[right]<height[left]
            #         if height[right] >= right_max:
            #             right_max = height[right]
            #             right-=1
            #         else:
            #             total_water = total_water + right_max - height[right]
            #             right-=1
            # return total_water
        