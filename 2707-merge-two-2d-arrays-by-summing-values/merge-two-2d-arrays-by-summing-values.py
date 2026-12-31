class Solution:
    def mergeArrays(self, nums1: List[List[int]], nums2: List[List[int]]) -> List[List[int]]:
        nums1=nums1+nums2
        nums1.sort()
        a=[]
        d=[]
        for i in range(len(nums1)):
            b=[]
            if nums1[i][0] in d:
                x=d.index(nums1[i][0])
                a[x][1]+=nums1[i][1]
            else:
                b.append(nums1[i][0])
                b.append(nums1[i][1])
                a.append(b)
                d.append(nums1[i][0])
        return a