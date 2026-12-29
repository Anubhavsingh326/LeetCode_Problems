class Solution(object):
    def isPalindrome(self, x):
        temp=x
        if x<0:
            return False
        num=0
        while temp>0:
            num=num*10+(temp%10)
            temp=temp//10
        if x==num:
            return True
        else:
            return False
Solution().isPalindrome(121)