class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        ss = []
        tt = []
        for i in s:
            ss.append(i)
        for j in t:
            tt.append(j)
        sss = sorted(ss)
        ttt = sorted(tt)
        if sss == ttt:
            return True
        else:
            return False
        