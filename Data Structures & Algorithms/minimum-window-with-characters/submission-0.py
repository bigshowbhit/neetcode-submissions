class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t)>len(s):
            return ""
        
        #1st step - Make a dictionary and find how many characters are there in t string
        i=0
        t_dict = {}
        while i<len(t):
            if t[i] not in t_dict:
                t_dict[t[i]] = 1
            else:
                t_dict[t[i]]+=1
            i+=1
        
        need = len(t_dict)
        have=0
        left = 0
        right = 0
        current_window = {}
        result = ""
        best_length = float("inf")

        while right<len(s):

            #add the current element to the current_window
            if s[right] not in current_window:
                current_window[s[right]]=1
            else:
                current_window[s[right]]+=1
            #check if the current element added to the window satifies the condition or not. the condition is to have that element present in t_dict with the same number of frequency counts
            if s[right] in t_dict and current_window[s[right]]==t_dict[s[right]]:
                have+=1
            #now check whether have==need, if yes then think of decreasing the size of the window
            while have==need:

                #Tracking the minimum length spo far with the dynamic size of the window
                if right-left+1 < best_length:
                    best_length = right-left+1
                    result=s[left:right+1]
                
                current_window[s[left]]-=1

                if s[left] in t_dict and t_dict[s[left]]>current_window[s[left]]:
                    have -= 1
                left+=1
            right+=1
        return result
        