class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if not(i.isalpha()):
                a.append(i)
        a=list(set(a))
        a.sort()
        if len(a)<2:
            return -1
        return int(a[-2])
                
            