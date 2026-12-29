"""
Input:
    - list[str] : strs
Output:
    - List[List[str]] : anagrams grouped together into sublists
Constraints: 
    - anagram: string that contains same characters as another string
    - length of strs: [1,1000]
    - length of strs[i]: [0,100]
    - possible chars: lowercase English characters

Plan:
1. Create variables
    - dict<tuple, List[str]> : each anagram grouped by their char count
2. For each string:
        For each char in string:
            create a list of length 26 with all entries of 0

            list[ord(char) - ord(a)] += 1

            convert list to tuple

            add tuple to dict and current string under value
3. Return list of all values in dict
"""

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramGroups = {}

        for currString in strs:
            charList = [0] * 26

            for char in currString:
                charList[ord(char) - ord('a')] += 1

            charTuple = tuple(charList)

            anagramGroups[charTuple] = anagramGroups.get(charTuple, [])
            anagramGroups[charTuple].append(currString)


        return list(anagramGroups.values())








