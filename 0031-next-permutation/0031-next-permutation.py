class Solution(object):
    def nextPermutation(self, nums):
        i = len(nums) - 2
        j = -1
        while i >= 0:
            if nums[i] < nums[i + 1]:
                j = i
                break
            i -= 1
        if j != -1:
            r = len(nums) - 1
            while r > j:
                if nums[r] > nums[j]:
                    nums[j], nums[r] = nums[r], nums[j]
                    break
                r -= 1
        l = j + 1
        r = len(nums) - 1
        while l < r:
            nums[l], nums[r] = nums[r], nums[l]
            l += 1
            r -= 1
        return nums
Solution().nextPermutation([1,3,2])