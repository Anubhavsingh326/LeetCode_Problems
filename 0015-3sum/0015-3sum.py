class Solution(object):
    def threeSum(self, nums):
        nums.sort()
        ans=[]
        for i in range(len(nums)):
            # if nums[i]==nums[i-1]:
            #     continue
            j=i+1
            k=len(nums)-1
            while j<k:
                if nums[i]+nums[j]+nums[k]>0:
                    k-=1
                if nums[i]+nums[j]+nums[k]<0:
                    j+=1
                if nums[i]+nums[j]+nums[k]==0 and i!=j and j!=k and i!=k:
                    if [nums[i],nums[j],nums[k]] not in ans:
                        ans.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
        return ans
Solution().threeSum([-1,0,1,2,-1,-4])
        