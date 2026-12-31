class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        if len(s) == 1:
            return s

        res = s[0]
        
        
        for i in range(len(s)):
            
            #see if there's an opportunity for an odd palindrome
            l, r = i-1, i+1
            print(f"my index is {i}, my l and r are {l}, {r}")
            local_len = 1
            while l in range(len(s)) and r in range(len(s)) and s[l] == s[r]:
                

                local_len += 2
                
                l -= 1
                r += 1

                #print(f"string i'm building is {s[l:r+1]}")
            
            #print(f"bounds: {l, r}")
            if local_len > len(res):
                res = s[l+1:r]

            
            
            #an even base
            if i < len(s) - 1 and s[i] == s[i + 1]:
                local_len = 2
                l = i - 1
                r = i + 2
                #how do we increment it
                while l in range(len(s)) and r in range(len(s)) and s[l] == s[r]:
                    local_len += 2
                    l -= 1
                    r += 1
                
            
            if local_len > len(res):
                res = s[l+1:r]


            #see if there's an opportunity for even palindrome
            #if s[i] == s[i+1]:





        return res