class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        target = {0: 1}
        res = 0
        running = 0
        for i in range(len(nums)):
            running+=nums[i]
            diff = running - k
            if (diff) in target:
                res += target.get(diff)
            
            target[running] = target.get(running,0) + 1
        return res