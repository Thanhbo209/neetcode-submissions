class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if len(nums) == 3 and sum(nums) == 0:
            return [nums]

        nums.sort()
        res = []

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            if nums[i] > 0: break
            target = -nums[i]
            k = len(nums) - 1
            j = i + 1
            while j < k:
                if nums[j] + nums[k] < target:
                    j+=1
                elif nums[j] + nums[k] > target:
                    k-=1
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1                     
                    k -= 1
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
        return res

        