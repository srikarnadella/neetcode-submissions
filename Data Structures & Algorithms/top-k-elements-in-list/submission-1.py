from collections import Counter
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        for item, count in Counter(nums).most_common(k):
            res.append(item)

        return res