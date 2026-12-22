class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        min = float('inf') 
        
        for s in strs: 
            if len(s) < min: 
                min = len(s) 
        # check the lowest value of the strick since it will determine the maximum common prefix

        index = 0
        while index < min: #index should be less than min because of maximum common prefix 
            for i in strs: #checking each elements 
                if i[index] !=  strs[0][index]: #here we are cehcking all the elements first position witht the first elements. 
                    return i[:index] #returning all the eletmets that are common 
            index += 1 
        return s[:index] #here we are returning all the elements if it is only one list or no list