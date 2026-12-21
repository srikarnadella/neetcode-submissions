class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        left = [1]
        leftRun = 1
        right = [1]
        rightRun = 1
        for i in range(len(nums) - 1):
            num = nums[i]
            leftRun = leftRun * num
            left.append(leftRun)
        for i in range(len(nums) - 1, 0, -1):
            num = nums[i]
            rightRun = rightRun * num
            right.append(rightRun)
        right.reverse()
        res = []
        
        for i in range(len(nums)):
            val = left[i] * right[i]
            res.append(val)


        return res


