"""
Input:
    - list[int] : nums
    - int : target
Output:
    - list[int] : [i, j] where nums[i] + nums[j] = target
Constraints:
    - i < j
    - every input has exactly one pair of indices that satisfy the conditon
    - values of nums: [-10,000,000, 10,000,000] 
    - lenght of nums: [2, 10,000]
    - values of target: [-10,000,000, 10,000,000] 
    - ordered in ascending order? 

Plan:
1. Create variables
    - seenNumbers : dict (keep track of nums : index)
2. For num in nums:
        difference = target - num

        if difference has been seen already:
            return the indexes of [seenNum, currNum]
        else:
            add [currNum : currIndex] to seenNumbers dict
"""

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seenNums = {}

        for i in range(len(nums)):
            difference = target - nums[i]

            if difference in seenNums: 
                return [seenNums[difference], i]
            else:
                seenNums[nums[i]] = i



