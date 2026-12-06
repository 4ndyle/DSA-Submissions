"""
Input:
    - List[int] : nums 
Output:
    - int: max amount of money you can rob without alerting the police 
Constraints:
    - range of nums: [0,100]
    - length of nums: [1,100]
Plan: 
Use recursion to take or skip house at n houses 

In order to avoid repeated calculations, use memoization to keep track of values 

Time - O(n): going through each value 
Space - O(n): at most n calls to the call stack + memo dict 
"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        memo = {}

        def most(n):
            # base case 
            if n == 0:
                return 0
            if n == 1:
                return nums[n-1]
            
            nonlocal memo
            if n in memo:
                return memo[n]

            # recurrence pattern
            skipHouseMoney = most(n - 1)
            takeHouseMoney = most(n - 2) + nums[n - 1]

            maxMoney = max(skipHouseMoney, takeHouseMoney)
            memo[n] = maxMoney

            return maxMoney

        return most(len(nums))