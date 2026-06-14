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
flight(destination="london", origin="PhnomPenh")