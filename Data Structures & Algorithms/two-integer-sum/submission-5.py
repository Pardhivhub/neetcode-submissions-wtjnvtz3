class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        mp={}
        
        for i, num in enumerate(nums):
            second= target-num
            if second in mp:
                return [mp[second],i]
            mp[num]=i
        return []

    

       