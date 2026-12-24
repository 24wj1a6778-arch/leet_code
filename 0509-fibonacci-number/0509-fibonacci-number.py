class Solution(object):
    def fib(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 1:
            return n
 
        # Build F(n) from the
        # previous two Fibonacci values.
        return (
            self.fib(n - 1)
            + self.fib(n - 2)
        )