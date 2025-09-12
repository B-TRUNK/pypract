#Write a function to count how many times each word appears in a sentence.
#Example: "the cat and the dog" → {"the": 2, "cat": 1, "and": 1, "dog": 1}

def word_count(sentence):
    words = sentence.split()
    counts = {}
    for word in words:
        counts[word] = counts.get(word, 0) + 1
    return counts

print(word_count("the cat and the dog"))


print('\n\n')


#Write a program that finds the second largest number in a list without using sorted().
#Example: [10, 5, 20, 8, 15] → 15

num_list = [10, 5, 20, 8, 15]
num_list.remove(max(num_list))
print(max(num_list))

"""
def second_largest(nums):
    first = second = float('-inf')
    for num in nums:
        if num > first:
            second = first
            first = num
        elif num > second and num != first:
            second = num
    return second

print(second_largest([10, 5, 20, 8, 15]))  # 15

"""

"""
Write a function that checks if a string is a palindrome.
Example: "racecar" → True, "hello" → False
"""
def is_palindrome(s):
    return s == s[::-1]

print(is_palindrome("racecar"))  # True
print(is_palindrome("hello"))    # False


"""
Write a Python program to generate the 
first n Fibonacci numbers using recursion.
"""
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

n = 10
fib_sequence = [fibonacci(i) for i in range(n)]
print(fib_sequence)

"""
Implement a basic calculator that supports +, -, *, / operations.
 The program should take two numbers
 and an operator from the user and print the result.
"""
def calculator(a, b, op):
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Invalid operator"

print(calculator(10, 5, '+'))  # 15
print(calculator(10, 5, '/'))  # 2.0



"""
Write a function that takes a list of integers and returns all unique pairs that sum up to a given target.
Example:
Input: nums = [2, 4, 3, 7, 5, -1], target = 6
Output: [(2, 4), (3, 3), (7, -1)] (order doesn’t matter)
"""
def two_sum_pairs(nums, target):
    seen = set()
    pairs = set()
    for num in nums:
        complement = target - num
        if complement in seen:
            pairs.add(tuple(sorted((num, complement))))
        seen.add(num)
    return list(pairs)

nums = [2, 4, 3, 7, 5, -1]
target = 6
print(two_sum_pairs(nums, target))  # [(2, 4), (7, -1)]
