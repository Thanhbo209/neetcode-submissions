from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        if len(nums) == k:
            return nums

        counts = defaultdict(int)
        res = []

        for num in nums:
            counts[num] +=1

        for _ in range(k):
            max_key = max(counts, key=counts.get)
            res.append(max_key)
            counts[max_key] = 0
            
        return res
        