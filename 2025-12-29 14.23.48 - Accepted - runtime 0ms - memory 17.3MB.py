class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        # Count numbers with even number of digits
        # Time: O(n * d) where d is avg digits, Space: O(1)
        def digit_count(n):
            count = 0
            while n:
                n //= 10
                count += 1
            return count
        
        return sum(1 for num in nums if digit_count(num) % 2 == 0)