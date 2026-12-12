"""
Input:
    - str : s
Output:
    - int : number of ways to decode s 
Constraints
    - length of s:  [1,100] 
    - values of s:  contains digits and may contain leading zeros 

Plan: 
1. Create a set to keep track of valid combinations of numbers
2. Use recursion to find different combinations of numbers 
    - left branch: take 1 number from string 
    - right branch: take 2 numbers from string 
3. Return length of set 
"""

class Solution:
    def numDecodings(self, s: str) -> int:
        validMapping = set()

        for i in range(1,27):
            validMapping.add(f"{i}")

        memo = {}

        def decode(index):
            # base case
            if index == len(s):
                return 1
            if index > len(s):
                return 0
            if index in memo:
                return memo[index]

            # recurrence pattern 
            oneStep = s[index:index+1]
            twoStep = s[index:index+2]

            totalWays = 0

            if oneStep in validMapping:
                totalWays += decode(index + 1)
            if twoStep in validMapping:
                totalWays += decode(index + 2)

            memo[index] = totalWays 
            return totalWays

        return decode(0)
        