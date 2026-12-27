class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        hash_set = set(nums) 
        count = 1
        start_nums = []
        
        for num in hash_set:
            if num - 1 not in hash_set:
                start_nums.append(num)

        for start in start_nums:
            current_cons = 1
            for num in hash_set:
                if start + 1 in hash_set:
                    current_cons +=1
                    start+=1

            if current_cons > count:
                count = current_cons
                
        return count