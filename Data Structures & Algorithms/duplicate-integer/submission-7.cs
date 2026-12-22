/*
Input:
    - int[] : nums
Output:
    - bool : if any value appears more than once
Constraints:
    - values of nums: [-10^9, 10^9] 
    - length of nums: [0, 10^5]

Plan: Use a set to keep track of the numbers in a set and iterate through each number. If a number is in set the already, then it contains a duplicate. 
*/

public class Solution {
    public bool hasDuplicate(int[] nums) {
        HashSet<int> seen = new HashSet<int>();

        foreach(int number in nums) {
            if (seen.Contains(number)) {
                return true;
            }

            seen.Add(number);
        }

        return false;
    }
}