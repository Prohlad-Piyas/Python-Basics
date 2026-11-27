# Q1. Create a class and an object with a method.
class Greeter:
    def greet(self):
        print("Hello from an object!")


greeter = Greeter()
greeter.greet()

# Q2. Create objects with attributes initialized by __init__().
class Student:
    def __init__(self, name, department):
        self.name = name
        self.department = department


student = Student("Asha", "CSE")
print(student.name)
print(student.department)

# Q3. Add a method that displays an object's information.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_info(self):
        print(f"{self.title} by {self.author}")


book = Book("Learning Python", "A. Writer")
book.display_info()

# Q4. Use a class attribute shared by every object.
class Course:
    school = "Python Academy"

    def __init__(self, title):
        self.title = title


course = Course("Python Basics")
print(course.title)
print(course.school)

# Q5. Create an instance method that updates an object's attribute.
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount


account = BankAccount("Rafi", 500)
account.deposit(250)
print(account.balance)

# Q6. Create a class method that creates an object from text.
class StudentRecord:
    def __init__(self, name, department):
        self.name = name
        self.department = department

    @classmethod
    def from_text(cls, text):
        name, department = text.split(",")
        return cls(name, department)


student = StudentRecord.from_text("Mina,CSE")
print(student.name, student.department)

# Q7. Create a static method for a calculation related to a class.
class Temperature:
    @staticmethod
    def celsius_to_fahrenheit(celsius):
        return (celsius * 9 / 5) + 32


print(Temperature.celsius_to_fahrenheit(25))

# Q8. Use inheritance to extend a base class.
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("The animal makes a sound.")


class Dog(Animal):
    def speak(self):
        print(f"{self.name} says woof!")


dog = Dog("Buddy")
dog.speak()

# Q9. Use super() to reuse a parent class initializer.
class Vehicle:
    def __init__(self, brand):
        self.brand = brand


class Car(Vehicle):
    def __init__(self, brand, model):
        super().__init__(brand)
        self.model = model


car = Car("Toyota", "Corolla")
print(car.brand, car.model)

# Q10. Demonstrate polymorphism with objects that share a method name.
class Cat:
    def speak(self):
        print("Meow")


class Cow:
    def speak(self):
        print("Moo")


for animal in (Cat(), Cow()):
    animal.speak()

# Q11. Protect an attribute by providing methods to update and read it.
class BankCustomer:
    def __init__(self, balance):
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount > 0:
            self._balance += amount


customer = BankCustomer(1000)
customer.deposit(300)
print(customer.balance)

# Q12. Compose one object inside another object.
class Engine:
    def start(self):
        return "Engine started"


class Motorcycle:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        print(self.engine.start())


motorcycle = Motorcycle(Engine())
motorcycle.start()

# Q13. Add a method that returns a readable object description.
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}: {self.price} BDT"


product = Product("Notebook", 120)
print(product)

# Q14. Create a subclass that overrides a parent method.
class Employee:
    def describe_role(self):
        return "General employee"


class Designer(Employee):
    def describe_role(self):
        return "Designs user experiences"


designer = Designer()
print(designer.describe_role())
