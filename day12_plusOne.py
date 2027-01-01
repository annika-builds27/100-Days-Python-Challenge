
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        for i in range(len(digits) - 1, -1, -1):

            if digits[i] < 9:
                digits[i] += 1
                return digits

            digits[i] = 0

        return [1] + digits

digits = [1, 2, 9]

obj = Solution()
result = obj.plusOne(digits)

print("Input:", [1, 2, 9])
print("After Plus One:", result)
