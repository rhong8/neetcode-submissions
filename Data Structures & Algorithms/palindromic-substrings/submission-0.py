class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0

        def expansion(l, r, s):
            count = 1

            nonlocal res

            while l >= 0 and r < len(s) and s[l] == s[r]:
                #local_len += 2
                    
                l -= 1
                r += 1
                count += 1

            return count
        


        for i in range(len(s)):
            res += expansion(i-1, i+1, s)
            if i < (len(s) - 1) and s[i] == s[i+1]:
                res += expansion(i-1, i+2, s)

        return res


