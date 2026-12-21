class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = { 0: 1}
        running = 0
        res = 0
        for i in range(len(nums)):
            running += nums[i]
            if running - k in prefix:
                res += prefix.get(running - k)
            prefix[running] = 1 + prefix.get(running, 0)
        return res
