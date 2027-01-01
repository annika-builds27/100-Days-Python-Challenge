
class Solution:
    def numberOfSteps(self, num: int) -> int:
        steps = 0

        while num > 0:
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1

            steps += 1

        return steps

num = 14

obj = Solution()
result = obj.numberOfSteps(num)

print("Input:", num)
print("Number of Steps:", result)
