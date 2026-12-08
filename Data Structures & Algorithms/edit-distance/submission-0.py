class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        n = len(word1)
        m = len(word2)
        
        dp = [ [0] * (m + 1)  for i in range(n + 1)]

        for i in range(n + 1):
            dp[i][0] = i

        for j in range(m + 1):
            dp[0][j] = j


        for i in range(1, n + 1):
            for j in range(1, m + 1):
                sol1 = dp[i - 1][j] + 1
                sol2 = dp[i][j - 1] + 1
                sol3 = dp[i - 1][j - 1] + 1
                sol4 = dp[i - 1][j - 1] + 1

                if word1[i - 1] == word2[j - 1]:
                    sol4 -= 1

                dp[i][j] = min(sol1, sol2, sol3, sol4)

        return dp[n][m]