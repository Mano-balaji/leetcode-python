class Solution:
    def searchInsert(self, nums: list[int], target: int) -> int:
        
        for i in nums:
            if i == target:
                return nums.index(i)
            else:
                nums.append(target)
                nums.sort()
                return nums.index(target)

        