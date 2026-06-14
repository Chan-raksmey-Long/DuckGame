# 1. Factorial
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)
print(factorial(5))  

# 2. Fibonacci
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
print(fibonacci(6))  

# 3. Sum of list
def sum_list(lst):
    if not lst:
        return 0
    return lst[0] + sum_list(lst[1:])
print(sum_list([1, 2, 3, 4, 5]))  

# 4. Countdown
def countdown(n):
    if n == 0:
        print("Go!")
        return
    print(n)
    countdown(n - 1)
countdown(3)

# 5. Power
def power(base, exp):
    if exp == 0:
        return 1
    return base * power(base, exp - 1)
print(power(2, 4))  

# 6. Reverse String
def reverse(s):
    if s == "":
        return ""
    return s[-1] + reverse(s[:-1])
print(reverse("hello"))  

# 7. Count Digits
def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)
print(count_digits(12345))  

# 8. Palindrome Check
def is_palindrome(s):
    if len(s) <= 1:
        return True
    if s[0] != s[-1]:
        return False
    return is_palindrome(s[1:-1])
print(is_palindrome("racecar"))  

# 9. Find max in list
def find_max(lst):
    if len(lst) == 1:
        return lst[0]
    rest = find_max(lst[1:])
    return lst[0] if lst[0] > rest else rest
print(find_max([5, 9, 2, 3, 1]))  

# 10. Multiply
def multiply(a, b):
    if b == 0:
        return 0
    return a + multiply(a, b - 1)
print(multiply(6, 8)) 