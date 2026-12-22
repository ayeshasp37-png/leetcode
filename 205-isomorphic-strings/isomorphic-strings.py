class Solution(object):
    def isIsomorphic(self, s, t):
        mapping1 = {}
        mapping2 = {}
        for i in range(len(s)):

            if s[i] in mapping1:
                if mapping1[s[i]] != t[i]:
                    return False
            else:
                mapping1[s[i]] = t[i]

            if t[i] in mapping2:
                if mapping2[t[i]] != s[i]:
                    return False
            else:
                mapping2[t[i]] = s[i]

        return True