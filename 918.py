class Solution(object):
    def maxSubarraySumCircular(self, nums):
        min_n = min(nums)
        if min_n >= 0 or len(nums) < 2: return sum(nums)
        ansp = max(nums)
        ansm = min(nums)
        sums = sum(nums)
        if ansp <= 0: return ansp
        
        ap = nums[0]
        am = nums[0]
        for i in nums[1:]:
            if ap < 0: ap = i
            else: ap += i
            if ap > ansp: ansp = ap
            
            if am > 0: am = i
            else: am += i
            if am < ansm: ansm = am
            
        # print(ansp, ansm, sums)
        return max(ansp, sums - ansm)