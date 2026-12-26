"""
Input:
    - string: s 
    - string: t 
Output:
    - bool : if both strings are anagrams of each other or not 
Constraints:
    - anagrams if 2 strings contain the same characters with each char appearing    the same number of times 
    - length of s and s: [1, 5 * 10^4] 
    - possible values of s and t: lowercase english characters 

Plan: 
1. Create variables 
    - Dictionary<string, int> : sDict
    - Dictionary<string, int> : tDict
2. If both dictionaries contain the same keys and values, return true
"""

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sDict = {}

        for char in s:
            sDict[char] = sDict.get(char, 0) + 1
        
        tDict = {}

        for char in t: 
            tDict[char] = tDict.get(char, 0) + 1
        
        return sDict == tDict