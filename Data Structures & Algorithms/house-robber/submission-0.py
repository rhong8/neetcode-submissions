class Solution:
    def rob(self, nums: List[int]) -> int:
        LEN = len(nums) 
        c_loot = [0] * len(nums) #cumulative loot you can get by robbing the house at i
        for i in range(len(nums)):
            a = i - 2
            b = i -3
            if a >= 0 and b >= 0:
                c_loot[i] = max(nums[i] + c_loot[a], nums[i] + c_loot[b])

            elif i == 2:
                c_loot[i] = c_loot[0] + nums[2]
            else:
                c_loot[i] = nums[i]
            

        #you may not rob two adjacent houses

        #intuition:
        #max loot, including using the house i
        
        print(c_loot)

        return max(c_loot[LEN-1], c_loot[LEN-2])
