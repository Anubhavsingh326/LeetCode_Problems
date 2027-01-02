class Solution(object):
    def isAnagram(self, s, t):
        if len(s)!=len(t):
            return False

        dic={}

        for i in s:
            if i not in dic:
                dic[i]=1
            else:
                dic[i]+=1

        for i in t:
            try:
                dic[i]-=1
            except:
                return False
                
        for i,j in dic.items():
            if j!=0:
                return False
        
        return True

Solution().isAnagram("anagram","nagaram")