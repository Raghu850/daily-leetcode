class Solution:
    def nextGreaterElement(self, nums1: List[int], nums: List[int]) -> List[int]:
        f={}
        s=[]
        for i in range(len(nums)-1,-1,-1):
            while s and nums[s[-1]]<=nums[i]:
                s.pop()
            if s:
                f[nums[i]]=nums[s[-1]]
            else:
                f[nums[i]]=-1
            s.append(i)
        l=[]
        for i in nums1:
            l.append(f[i])
        return l