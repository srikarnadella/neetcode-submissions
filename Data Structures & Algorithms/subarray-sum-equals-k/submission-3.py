class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        appeared = {0:1}
        running, count = 0 ,0

        for i in range(len(nums)):
            running += nums[i]

            if running - k in appeared:
                count += appeared[running - k]
            
            appeared[running] = appeared.get(running, 0) + 1
        return count
