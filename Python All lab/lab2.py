# 1. RECURSIVE FUNCTIONS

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

# 6. Reverse string
def reverse(s):
    if s == "":
        return ""
    return s[-1] + reverse(s[:-1])
print(reverse("hello"))  

# 7. Count digits
def count_digits(n):
    if n < 10:
        return 1
    return 1 + count_digits(n // 10)
print(count_digits(12345))  

# 8. Palindrome check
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
print(find_max([3, 7, 1, 9, 2]))  

# 10. Multiply
def multiply(a, b):
    if b == 0:
        return 0
    return a + multiply(a, b - 1)
print(multiply(4, 3))  # 12


# 2. DEFAULT PARAMETER FUNCTIONS

# 1. Greet
def greet(name, msg="Hello"):
    print(f"{msg}, {name}!")
greet("Alice")
greet("Bob", "Hi")

# 2. Power
def power2(n, exp=2):
    return n ** exp
print(power2(4))   
print(power2(4, 3)) 

# 3. Repeat word
def repeat(word, times=3):
    print((word + " ") * times)
repeat("why")
repeat("go", 5)

# 4. Area
def area(w, h=10):
    return w * h
print(area(5))    
print(area(5, 4)) 

# 5. Discount
def discount(price, percent=10):
    return price - (price * percent / 100)
print(discount(100))     
print(discount(100, 20)) 

# 6. Introduce
def introduce(name, age=18):
    print(f"Name: {name}, Age: {age}")
introduce("John")
introduce("Jane", 25)

# 7. Add
def add(a, b=10):
    return a + b
print(add(5))    
print(add(5, 3))

# 8. Multiply
def times(a, b=2):
    return a * b
print(times(6))    
print(times(6, 4)) 

# 9. Make email
def make_email(name, domain="gmail.com"):
    return f"{name}@{domain}"
print(make_email("alice"))
print(make_email("bob", "yahoo.com"))

# 10. Count char
def count_char(text, char="a"):
    return text.count(char)
print(count_char("banana"))      
print(count_char("banana", "n"))


# 3. KEYWORD ARGUMENT FUNCTIONS

# 1. Greet user
def greet_user(name, age):
    print(f"Hi {name}, you are {age}!")
greet_user(name="Alice", age=22)

# 2. Add
def add2(a, b):
    return a + b
print(add2(b=5, a=3))  

# 3. Order food
def order(item, qty):
    print(f"{qty}x {item}")
order(qty=2, item="Burger")

# 4. Rectangle
def rectangle(w, h):
    print(f"Width: {w}, Height: {h}")
rectangle(h=5, w=10)

# 5. Send message
def send(sender, receiver, msg):
    print(f"{sender} to {receiver}: {msg}")
send(msg="Hey!", receiver="Bob", sender="Alice")

# 6. BMI
def bmi(weight, height):
    print(f"BMI: {weight / height ** 2:.2f}")
bmi(height=1.75, weight=70)

# 7. Register student
def register(student, course):
    print(f"{student} joined {course}")
register(course="Python", student="John")

# 8. Book info
def book(title, author):
    print(f"'{title}' by {author}")
book(author="Orwell", title="1984")

# 9. Login
def login(username, password):
    print(f"Logging in: {username}")
login(password="1234", username="admin")

# 10. Flight
def flight(origin, destination):
    print(f"{origin} to {destination}")
flight(destination="Tokyo", origin="Seoul")