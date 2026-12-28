class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        dico={}
        for i,n in enumerate(nums):
            if target-n in  dico:
                return [dico[target-n],i]
            else:
                dico[n]=i