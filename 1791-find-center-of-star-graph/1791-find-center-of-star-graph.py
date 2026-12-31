class Solution(object):
    def findCenter(self, edges):
        """
        :type edges: List[List[int]]
        :rtype: int
        """
        # valid star graph problem where only center node will have (n-1) degree 
        # rest of the node will have 1 degree 
        dic = {} 

        for edge in edges: 
            if edge[0] in dic: 
                dic[edge[0]] += 1
            else: 
                dic[edge[0]] = 1

            if edge[1] in dic: 
                dic[edge[1]] += 1
            else: 
                dic[edge[1]] = 1
            
        return max(dic, key=dic.get) 