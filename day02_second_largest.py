
class Solution:
    def getSecondLargest(self, arr):
        largest = float('-inf')
        second = float('-inf')

        for num in arr:
            if num > largest:
                second = largest
                largest = num
            elif largest > num > second:
                second = num

        return second if second != float('-inf') else -1


arr = [12, 35, 1, 10, 34, 1]

obj = Solution()
result = obj.getSecondLargest(arr)

print("List:", arr)
print("Second Largest:", result)
