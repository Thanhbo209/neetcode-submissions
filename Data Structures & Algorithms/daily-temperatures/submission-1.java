class Solution {
    public int[] dailyTemperatures(int[] temperatures) {
        Deque<Integer> stack = new ArrayDeque<>();
        int[] res = new int[temperatures.length];

        for (int i = 0; i < temperatures.length; i++) {
            while (stack.size() != 0 && temperatures[i] > temperatures[stack.peek()]) {
                int prev_idx = stack.pop();
                res[prev_idx] = i - prev_idx;
            }

            stack.push(i);
        }

        return res;
    }
}