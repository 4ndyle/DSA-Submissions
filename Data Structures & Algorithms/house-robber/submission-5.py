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
Convert to DP solution using DP array to keep track of calcualted values from 
previous steps 

Time - O(n): going through each value 
Space - O(n): at most n calls to the call stack + dp array
"""

class Solution:
    def rob(self, nums: List[int]) -> int:
        most = [0] * (len(nums) + 1)
        
        for n in range(1, len(nums) + 1):
            if n == 1:

                most[n] = nums[n - 1]
                continue

            skipHouseMoney = most[n-1]
            takeHouseMoney = most[n-2] + nums[n-1]

            most[n] = max(skipHouseMoney, takeHouseMoney)
        
        return most[-1]