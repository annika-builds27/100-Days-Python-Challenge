
class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n % 2 == 0:
            return n
        return n * 2

n = 5

obj = Solution()
result = obj.smallestEvenMultiple(n)

print("Input:", n)
print("Smallest Even Multiple:", result)
