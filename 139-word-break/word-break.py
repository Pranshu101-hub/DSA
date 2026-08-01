class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False for i in range(len(s)+1)]
        dp[0] = True
        for i in range(1,len(s)+1):
            #print(i,s[i-1],dp)
            for j in wordDict:
                try:
                    if j == s[i-len(j):i] and dp[i-len(j)]:
                        dp[i] = True
                        
                except:
                    continue
        #print(dp)
        return dp[-1]