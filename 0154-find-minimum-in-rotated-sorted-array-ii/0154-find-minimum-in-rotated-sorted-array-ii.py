class Solution(object):
    def findMin(self, nums):
        l,h=0,len(nums)-1
        min=100000
        while l<=h:
            mid=(l+h)//2
            if nums[mid]<min:
                min=nums[mid]
            if nums[l]==nums[mid]==nums[h]:
                h-=1
                continue
            elif nums[l]==nums[h]:
                h-=1
                continue
            if nums[l]<=nums[mid] and nums[l]<=nums[h]:
                if nums[l]==nums[mid]:
                    l=mid+1
                else:
                    h=mid-1
            elif nums[h]<=nums[mid] and nums[h]<=nums[l]:
                if nums[mid]==nums[h]:
                    h=mid=1
                else:
                    l=mid+1
            elif nums[mid]<=nums[l] and nums[mid]<=nums[h]:
                l+=1
                h-=1
        return min

Solution().findMin([1,2,2,2,0,1,1])