class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        p = str(abs(x))
        q = p[::-1]

        limit = "2147483648" if x < 0 else "2147483647"

        if len(q) > len(limit) or (len(q) == len(limit) and q > limit):
            return 0

        q = int(q)

        if x < 0:
            q = -q

        return q