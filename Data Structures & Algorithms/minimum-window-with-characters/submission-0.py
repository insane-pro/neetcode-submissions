class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t) or t=='':
            return ""
        
        count = Counter(t)
        window={}
        start = 0
        res = [-1,-1]
        reslen=float('inf')
        have,need=0,len(count)
        for end in range(len(s)):
            c=s[end]
            window[c]=1+window.get(c,0)
            if c in count and window[c]==count[c]:
                have+=1
            while have==need:
                if end-start+1<reslen:
                    res=[start,end]
                    reslen=end-start+1
                window[s[start]]-=1
                if s[start] in count and window[s[start]]<count[s[start]]:
                    have-=1
                start+=1
        l,r=res
        return s[l:r+1] if reslen!=float('inf') else ''
        