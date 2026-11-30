class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS = {}
        countT = {}
        for i in s:
            countS[i] = countS.get(i,0) +1
        for a in t:
            countT[a] = countT.get(a,0) + 1
            
        return countS == countT

