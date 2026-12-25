class Solution:
    def countSubstrings(self, s: str) -> int:
        


        resLen = 0


        for i in range(len(s)):
            resLen += self.countPali(s, i, i)
            resLen += self.countPali(s, i, i + 1)


        return resLen




    def countPali(self, s, l, r):
        count = 0
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1

            l -= 1
            r += 1

        return count








    