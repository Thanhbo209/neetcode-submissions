class Solution {
    public boolean hasDuplicate(int[] nums) {
        Set<Integer> set = new HashSet<>();
        int freq = 0;
        for (int num : nums) {
            if (set.contains(num)) {
                freq += 1;
            }

            set.add(num);
        }

        return freq != 0;
    }
}