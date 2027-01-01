class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        total = sum(nums[:k])
        max_sum = total 
        window_sum = total
        for i in range(k,len(nums)):
            window_sum +=nums[i]
            window_sum -=nums[i-k]

            if window_sum > max_sum:
                max_sum = window_sum
        max_sum = max_sum/k
        return max_sum