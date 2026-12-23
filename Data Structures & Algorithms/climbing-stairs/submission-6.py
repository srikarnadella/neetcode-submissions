class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 4:
            return n
        arr = [0] * n
        arr[0] = 1
        arr[1] = 2
        arr[2] = 3
        for i in range(3, n):
            arr[i] = arr[i - 1] + arr[i-2]
        '''
        4:
            1 + 1 + 1 + 1
            2 + 1 + 1
            1 + 2 + 1
            1 + 1 + 2
            2 + 2
        '''

        return arr[-1]