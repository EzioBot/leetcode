class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        answer = []
        total = 1 
        left = [] 
        right = [] 

        left.append(total)
        for i in range(len(nums)-1): 
            total = total * nums[i] 
            left.append(total)
            
        # print(left)

        total = 1 
        for i in range(len(nums)-1,0,-1): 
            total = total * nums[i] 
            right.append(total)
        right.reverse()
        right.append(1)
        # print(right)

        total = 1 
        for i in range(len(nums)):
            total = left[i] * right[i]
            answer.append(total)
        # print(answer)
        return answer