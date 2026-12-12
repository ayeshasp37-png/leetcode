class Solution(object):
    def numberOfPoints(self, nums):
        s=set()
        for car in nums:
            start=car[0]
            end=car[1]
            for i in range(start,end+1):
                s.add(i)
        return len(s)         
        
        