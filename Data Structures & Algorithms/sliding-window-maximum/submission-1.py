class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        # 
        from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        dq = deque()  # stores indices
        result = []

        for right in range(len(nums)):

            # Rule 1 - kick out smaller elements from back
            while dq and nums[dq[-1]] < nums[right]:
                dq.pop()

            # add current index to back
            dq.append(right)

            # Rule 2 - kick out if front is outside window
            if dq[0] < right - k + 1:
                dq.popleft()

            # window is fully formed, record the max
            if right >= k - 1:
                result.append(nums[dq[0]])

        return result







        #this is brute force - takes O(n*k) where n is the total number of elements and k is size of the window as for every window it needs to scan the maximum and what if the window is large enough then it needs to scan throughout the whole window
        # return_list = []
        
        # left = 0

        # while left<=len(nums)-k:
        #     right = left
        #     maximum = nums[left]

        #     while right<left+k:
        #         if nums[right]>maximum:
        #             maximum = nums[right]
        #         right+=1
        #     return_list.append(maximum)

        #     left+=1
        # return return_list
            

        