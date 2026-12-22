class Solution {
    public int[] getConcatenation(int[] nums) {
        int n = nums.length;
        int[] newArray = new int[n * 2];
        for (int i = 0; i < nums.length; i++) {
            newArray[i] = nums[i];
            newArray[i + n] = nums[i];
        }

        return newArray;
    }
}