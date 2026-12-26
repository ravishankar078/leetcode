class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        a=set(bulbs)
        b=[]
        for i in a:
            if bulbs.count(i)%2!=0:
                b.append(i)
        return sorted(b)
