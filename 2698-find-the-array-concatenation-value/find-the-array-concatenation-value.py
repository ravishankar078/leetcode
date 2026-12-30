class Solution:
    def findTheArrayConcVal(self, nums: List[int]) -> int:
        a=0
        n=len(nums)
        mid=n//2
        i=0
        while(i<mid):
            a+=int(str(nums[i])+str(nums[n-i-1]))
            i+=1
        if n%2:
            a+=nums[mid]
        return a
            