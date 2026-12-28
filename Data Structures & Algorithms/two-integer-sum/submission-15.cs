public class Solution {
    public int[] TwoSum(int[] nums, int target) {
        Dictionary<int, int> seenNums = new();
        int[] res = [0,0];

        for (int i = 0; i < nums.Length; i++) {
            int difference = target - nums[i];

            if (seenNums.ContainsKey(difference)) {
                res = [seenNums[difference], i];
                break;
            }
            else {
                seenNums[nums[i]] = i;
            }
        }

        return res;
    }
}
