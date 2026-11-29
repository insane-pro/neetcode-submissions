class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n=len(s1)
        s1=Counter(s1)
        start=0
        print(s1)
        for end in range(start,len(s2)):
            window=s2[start:end+1]
            print(window)
            if Counter(window)==s1:
                return True
            if window[0] not in s1.keys() or len(window)>=n:
                start+=1
        return False