from typing import List
from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = defaultdict(list)
        for string in strs:
            char_count = [0] * 26
            for ch in string:
                char_count[ord(ch) - ord('a')] += 1
            
            key = tuple(char_count)
            m[key].append(string)

        ans = []

        for key, value in m.items():
            ans.append(value)

        return ans
        

    
print(Solution().groupAnagrams(["eat","tea","tan","ate","nat","bat"]))
print(Solution().groupAnagrams(["ddddddddddg","dgggggggggg"]))


