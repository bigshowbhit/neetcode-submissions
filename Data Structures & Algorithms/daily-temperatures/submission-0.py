class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []
        #we store the indices in the stack and not the values

        for temp in range(len(temperatures)):
            #temp starts from 0 so will 0th index will get added to the stack
            if not stack:
                stack.append(temp)
                
            else:
                
                while stack and temperatures[stack[-1]] < temperatures[temp]:
                    removedIndex = stack.pop()
                    result[removedIndex] = temp - removedIndex
                stack.append(temp)
        return result
