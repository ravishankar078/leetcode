class Solution:
    def resultArray(self, nums: List[int]) -> List[int]:
        a=[]
        b=[]
        for i in range(len(nums)):
            if i<2:
                if i==0:
                    a.append(nums[i])
                else:
                    b.append(nums[i])
            else:
                if a[-1]>=b[-1]:
                    a.append(nums[i])
                else:
                    b.append(nums[i])
        return a+b