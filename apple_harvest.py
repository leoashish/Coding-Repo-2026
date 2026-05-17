from typing import List


class Solution:
    def isItPossibleToHarvest(self, apples: List[int], num: int, h: int) -> bool:
        count =0
        if num ==0:
            return False
        
        for a in apples:
            count += a//num
        
        return count <=h
    
    
    def minHarvestRate(self, apples: List[int], h: int) -> int:
        n = len(apples)
        

        l =1
        r = max(apples)

        ans = l
        while l < r:
            m = l + (r-l)//2
            if self.isItPossibleToHarvest(apples, m, h):
                r = m-1
                ans = m
            else:
                l = m +1

        return ans
    
print(Solution().minHarvestRate([3,6,7,11], 8))