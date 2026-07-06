class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        
        # Ask - we are given an array of height of bars and have to return the area formed by possible combinatiuon of rectnagles in the histogram
        # Area = (length)*width of the bar. 
        # Algo - Iterate over the list and find the minimum height of all the bars first

        my_stack = []
        area = 0

        for hts in range(len(heights)):
            if not my_stack:
                my_stack.append(hts)
            else:
                while my_stack and heights[hts]<heights[my_stack[-1]]:
                    poppedBarIdx = my_stack.pop()
                    left = my_stack[-1] if my_stack else -1
                    width = hts - left - 1
                    area = max(area, heights[poppedBarIdx] * width)
                my_stack.append(hts)
        # okay so the for loop will go to each bar one by one and see if there are shorter bars or not. If there are it will pop and calculate the area but if no shorter bars are found then indexes that were pushed in the for loop are still waiting in the stack and no area was calculated.
        # So we run another loop and pop them manually and find the max area

        while my_stack:
            poppedBarIdx = my_stack.pop()
            left = my_stack[-1] if my_stack else -1
            width = len(heights) - left - 1
            area = max(area, width * heights[poppedBarIdx])
        return area