class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()

        i,j = 0,0
        count = 0
        while j < len(s) and i < len(g):
            if g[i] <= s[j]:
                i+=1
                j+=1
                count+=1
            else:
                j+=1

        return count