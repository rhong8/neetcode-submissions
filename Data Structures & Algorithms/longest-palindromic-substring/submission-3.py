class Solution:
    def longestPalindrome(self, s: str) -> str:
        res = s[0]


        #collapse it into a method 
        def expansion(l, r, s, local_len):
            #print(f"My left bound is {l} and my right bound is {r}. The string considered is {s[l:r]}")
            '''
            if local_len == 1: 
                print("odd") 
            else:
                print("even")
            '''
            nonlocal res

            while l >= 0 and r < len(s) and s[l] == s[r]:
                local_len += 2
                    
                l -= 1
                r += 1

                #print(f"string i'm building is {s[l:r+1]}")
                
                #print(f"bounds: {l, r}")
            if local_len > len(res):
                    
                res = s[l+1:r]


        for i in range(len(s)):
            print(f"At index {i}")
            expansion(i-1, i+1, s, 1)
            if i < len(s) - 1 and s[i] == s[i+1]:
                expansion(i-1, i+2, s, 2)

  


        return res