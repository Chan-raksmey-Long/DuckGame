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

# 3. Repeat Word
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

# 9. Make Email
def make_email(name, domain="gmail.com"):
    return f"{name}@{domain}"
print(make_email("kaice"))
print(make_email("bob", "daiko.com"))

# 10. Count Char
def count_char(text, char="a"):
    return text.count(char)
print(count_char("apple"))      
print(count_char("apple", "n"))