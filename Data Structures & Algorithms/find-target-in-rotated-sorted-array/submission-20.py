class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0 
        r = len(nums) - 1
        
        while l <= r: 
            m = (l + r) // 2
            if nums[m] == target: 
                return m
            
            elif nums[l] <= nums[m]: 
                if nums[l] <= target <= nums[m]:
                    r -= 1
                else: 
                    l += 1
            
            else:
                if nums[m] <= target <= nums[r]:
                    l += 1
                else: 
                    r -= 1
        return -1