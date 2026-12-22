class Solution {
    getConcatenation(nums: number[]): number[] {
        const n = nums.length;
        const newArray = new Array<number>(n).fill(0);
        
        for (let i = 0; i < nums.length; i++) {
            newArray[i] = nums[i];
            newArray[i + n] = nums[i];
        }

        return newArray;
    }
}
