class NumArray:

    def __init__(self, nums: List[int]):
        self.array = nums
        self.running = []
        runningSum = 0
        for num in nums:
            runningSum += num
            self.running.append(runningSum)


    def sumRange(self, left: int, right: int) -> int:
        print(self.running)
        return self.running[right] - self.running[left-1] if left > 0 else  self.running[right]


# Your NumArray object will be instantiated and called as such:
# obj = NumArray(nums)
# param_1 = obj.sumRange(left,right)