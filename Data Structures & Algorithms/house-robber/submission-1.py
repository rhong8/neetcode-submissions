class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1,rob2 = 0,0
        temp = 0
        for i in range(len(nums)):
            #either take the current element and the element from i-2, or just take element from i-1 
            temp = max(rob1 + nums[i], rob2)
            rob1 = rob2
            rob2 = temp
            #the index advances

        
        return temp