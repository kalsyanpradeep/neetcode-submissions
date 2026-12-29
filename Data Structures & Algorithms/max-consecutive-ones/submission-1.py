class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        consecutiveOnes, maxConsecutiveOnes = 0, 0

        for num in nums:
            consecutiveOnes = consecutiveOnes + 1 if num else 0            
            maxConsecutiveOnes = max(consecutiveOnes, maxConsecutiveOnes)
        
        return maxConsecutiveOnes