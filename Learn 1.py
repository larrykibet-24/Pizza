import random

print("Hello, World!", end=" ")
# print("i will print on the same line.")

print("I am ", 18, "years old.")

print("I am", 25)

carname = "Volvo"

print(carname)

x = "awesome"

print(x)


def myfunc():
    global x
    x = "fantastic"
    print("Python is " + x)


myfunc()

print("Python is " + x)

x = 1j

print(type(x))

x = ("apple", "banana", "cherry")

print(x)

x = range(6)
print(x)

x = 5
y = 3.14
z = "Hello"

print(type(x), type(y), type(z))

print(random.randrange(1, 10))

a = """Lorem ipsum dolor sit amet"""

print(a)

a = "Hello, World!"
print(a[1])

for x in "banana":
    print(x)

fruits = ["apple", "banana", "cherry"]
for x in fruits:
    if x == "banana":
        break
    print(x)


for x in range(6):
    print(x)
    
for x in range (2, 30, 3):
    if x==20: break
    print(x)
else:
    print("Finally finished!")

adj=["red","big","tasty"]
fruits=["apple","banana","cherry"]

for x in adj:
    for y in fruits:
        print(x,y)

for x in [0, 1, 2]:
    pass

def my_function():
    print("Hello from a function")

my_function()
my_function()
my_function()

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

print(fahrenheit_to_celsius(77))
print(fahrenheit_to_celsius(95))
print(fahrenheit_to_celsius(50))

def get_greeting():
    return "Hello from a function"

print(get_greeting())

def my_function():
    pass

def my_function(fname):
    print(fname + " Refsnes")
    
my_function("Emil")
my_function("Tobias")
my_function("Linus")

def my_function(fname, lname):
    print(fname + " " + lname)
    
my_function("Emil", "Refsnes")

def my_function(name = "friend"):
    print("Hello",name)
    
my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")

def my_function(animal,name):
    print("I have a",animal)
    print("My",animal +"'s name is",name)
    
my_function(animal = "dog", name = "Buddy")

def my_function(animal,name):
    print("I have a",animal)
    print("My",animal +"'s name is",name)
    
my_function("dog","Buddy")

def my_function(animal, name, age):
    print("I have a", age, "year old", animal, "named", name)

my_function("dog", name = "Buddy", age = 5)

def my_function(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)