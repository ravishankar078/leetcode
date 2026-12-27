class Solution:
    def earliestFinishTime(self, landStartTime: List[int], landDuration: List[int], waterStartTime: List[int], waterDuration: List[int]) -> int:
        c=[]
        n=len(landDuration)
        m=len(waterStartTime)
        for i in range(n):
            a=landDuration[i]+landStartTime[i]
            for j in range(m):
                if a>waterStartTime[j]:
                    c.append(a+waterDuration[j])
                else:
                    c.append(waterDuration[j]+waterStartTime[j])
        for j in range(0,m):
            b=waterDuration[j]+waterStartTime[j]
            for i in range(0,n):
                if b>landStartTime[i]:
                    c.append(b+landDuration[i])
                else:
                    c.append(landDuration[i]+landStartTime[i])
        return min(c)