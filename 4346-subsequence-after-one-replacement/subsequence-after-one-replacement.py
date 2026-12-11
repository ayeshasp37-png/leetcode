class Solution(object):
    def canMakeSubsequence(self, s, t):
        n, m = len(s), len(t)

        left = [-1] * n
        j = 0

        for i in range(n):
            while j < m and s[i] != t[j]:
                j += 1
            if j == m:
                break
            left[i] = j
            j += 1

        if n == 0 or left[n - 1] != -1:
            return True

        right = [-1] * n
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and s[i] != t[j]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1

        for i in range(n):
            if i > 0 and left[i - 1] == -1:
                continue
            if i < n - 1 and right[i + 1] == -1:
                continue

            p = -1 if i == 0 else left[i - 1]
            q = m if i == n - 1 else right[i + 1]

            if p + 1 < q:
                return True

        return False