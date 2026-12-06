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
        most = [0] * (len(nums) + 1)
        
        for n in range(1, len(nums) + 1):
            if n == 1:
                # print(f"nums[{n-1}] = {nums[n - 1]}")
                most[n] = nums[n - 1]
                continue

            skipHouseMoney = most[n-1]
            takeHouseMoney = most[n-2] + nums[n-1]

            most[n] = max(skipHouseMoney, takeHouseMoney)
        
        # print(most)
        return most[-1]