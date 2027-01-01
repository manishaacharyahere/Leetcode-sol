class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        prefixsum=0
        maxlength=0
        prefixmap={0:-1}
        for i,num in enumerate(nums):
            if num == 0:
                prefixsum-=1
            else:
                prefixsum+=1
            if prefixsum in prefixmap:
                length = i- prefixmap[prefixsum]
                maxlength=max(length,maxlength)
            else:
                prefixmap[prefixsum]=i
        return maxlength