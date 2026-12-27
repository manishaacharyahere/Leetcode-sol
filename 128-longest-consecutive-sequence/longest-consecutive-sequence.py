class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        s= set(nums)
        best= 0
        for i in s:
            if i-1 not in s:
                curr = i
                while curr +1 in s:
                    curr +=1
                best = max(best, curr-i+1)
        return best