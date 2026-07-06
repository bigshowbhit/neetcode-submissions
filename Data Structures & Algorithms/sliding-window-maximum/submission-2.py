class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:

        # deque stores indices and not values, we use deque when we have to remove/add from both the end of the list.
        # deque is faster and is always in descending - max is always at the front

        #so dq[-1] - has indices while nums[dq[-1]] has the actual value at that index

        dq = deque()
        result = []
        right = 0

        for right in range(len(nums)):

            while dq and nums[right]>nums[dq[-1]]:
                dq.pop()    # remove from back from the deque as current element is > the element in the deque
            
            dq.append(right) # as deque stores indices we store the index right.
            
            # check the old element if there is that is kick out the forst element of the deque if it lies outside the window
            if dq[0]<right-k+1:
                dq.popleft()
            
            # check if the window contains proper number of elements or not
            if right>=k-1:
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
            

        