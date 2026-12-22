/*
Input:
    - int[] : nums
Output:
    - bool : if any value appears more than once
Constraints:
    - values of nums: [-10^9, 10^9] 
    - length of nums: [0, 10^5]

Plan: Use 2 for loops to go through each number and see it there is another number
that matches with it
*/

public class Solution {
    public bool hasDuplicate(int[] nums) {
        for (int i = 0; i < nums.Length; i++) {
            for (int j = i + 1; j < nums.Length; j++) {
                if (nums[i] == nums[j]) {
                    return true;
                }
            }
        }

        return false;
    }
}