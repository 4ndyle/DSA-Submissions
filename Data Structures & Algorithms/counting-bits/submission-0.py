"""
Input:
    - int : n
Output:
    - list[int] : ans where ans[i] is the number of 1's in the binary representation of i
Constraints:
    - ans is of length n+1
    - no built-in functions
    - values of n: [0,10^5]

Plan:
Create a DP array of lengnth n + 1 and iterate through

To calculate the number of bits, use pattern:
nums[i] = nums[i // 2] + (i % 2)

Each can be represented by:

Break bits down into 2 parts:
    - least significant: rightmost bit
    - rest of bits: everything other than the last bit

The dp array will store the number of bits at each iteration

so at each iteration, calculate: 
"""

class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0] * (n+1)

        for i in range(len(dp)):
            dp[i] = dp[i // 2] + (i % 2)

        return dp