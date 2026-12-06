"""
Input:
    - List[int] : nums 
Output:
    - int: max amount of money you can rob without alerting the police 
Constraints:
    - range of nums: [0,100]
    - length of nums: [1,100]
Plan: 
1. Use recursion to take or skip house at n houses 
2. In order to avoid repeated calculations, use memoization to keep track of values 
3. Convert to DP solution using DP array to keep track of calcualted values from 
previous steps 
4. Eliminate DP array and use variables to keep track of previous calcuated values 

Time - O(n): going through each value 
Space - O(n): at most n calls to the call stack + dp array
"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        skipPrevMaxMoney = 0 
        prevMaxMoney = 0
        maxMoney = 0
        
        for n in range(1, len(nums) + 1):
            skipHouseMoney = prevMaxMoney
            takeHouseMoney = skipPrevMaxMoney + nums[n-1]

            skipPrevMaxMoney = prevMaxMoney

            maxMoney = max(skipHouseMoney, takeHouseMoney)
            prevMaxMoney = maxMoney
        
        return maxMoney