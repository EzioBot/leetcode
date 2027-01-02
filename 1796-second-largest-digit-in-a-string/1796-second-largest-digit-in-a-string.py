class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
                
        new = []

        for i in s: 
            if i.isdigit(): 
                new.append(int(i))  
        new = list(sorted(set(new)))

        if len(new) >= 2: 
            return (new[-2])
        else:
            return (-1)
   
        