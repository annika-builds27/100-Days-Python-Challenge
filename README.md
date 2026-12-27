# 100-Days-Python-Challenge
MY 100 days python coding challenge
## Day 1 - Find the Largest Number

### Problem
Find the largest number in a given list of integers.

### Python Concepts Used
- Lists
- Variables
- For Loop
- If Condition
- Print Function

### Code
```python
numbers = [15, 30, 10, 45, 20]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print(largest)

Output:
45

Status:
Completed
