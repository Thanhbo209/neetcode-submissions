class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        n = len(nums)
        new_arr = [0] * (n * 2)

        for i in range(len(nums)):
            new_arr[i] = nums[i]
            new_arr[i + n] = nums[i]

        return new_arr