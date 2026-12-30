class Solution:
    def rob(self, nums: List[int]) -> int:
        
        def helper(start, end):
            rob1,rob2 = 0,0
            temp = 0

            for i in range(start, end):
                #either take the current element and the element from i-2, or just take element from i-1 
                temp = max(rob1 + nums[i], rob2)
                rob1 = rob2
                rob2 = temp
                #the index advances
            
            return temp


        
        
        return max(nums[0],helper(1, len(nums)), helper(0, len(nums) - 1))