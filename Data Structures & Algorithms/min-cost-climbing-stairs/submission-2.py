class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        #cumulative cost of steps taken thus far
        val_a = 0
        val_b = 0


        for i in range(2, len(cost) + 1):
            val_a, val_b = val_b, min(val_a + cost[i-2], val_b + cost[i-1])
        
        return val_b



        #Rewriting the solution to Min Cost Climbing Stairs

        #Let's see: either mutate the array, or 