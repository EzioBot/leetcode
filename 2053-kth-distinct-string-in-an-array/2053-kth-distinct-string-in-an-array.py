class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        
        # find the duplicates using dic? 
        dic = {}

        for i in arr:
            if i in dic:
                dic[i] += 1
            else:
                dic[i] = 1

        count = 0

        for i in arr:
            if dic[i] == 1:
                count += 1

            if count == k:
                return i

        return ""