class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        consecutiveOnes, maxConsecutiveOnes = 0, 0

        for num in nums:
            if num == 1:
                consecutiveOnes += 1
                if maxConsecutiveOnes < consecutiveOnes:
                    maxConsecutiveOnes = consecutiveOnes
            else:
                consecutiveOnes = 0
        
        return maxConsecutiveOnes