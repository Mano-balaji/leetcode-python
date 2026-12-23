class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        l = 0
        r = len(nums) - 1

        result = [0] * len(nums)
        pos = len(nums) - 1

        while l <= r:
            if abs(nums[l]) > abs(nums[r]):
                result[pos] = nums[l] ** 2
                l += 1
            else:
                result[pos] = nums[r] ** 2
                r -= 1

            pos -= 1

        return result