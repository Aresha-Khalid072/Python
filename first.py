print("I like Pizaa!")
# This is my python Program


# Variables
# Container for a value


# Strings
first_name="AK"
food="pizza"
email="Ak123@fake.com"
print(first_name)
print(f"Hello {first_name}")
print(f"You like {food}")
print(f"Your email is {email}")

# Integers
age=21
quantity=3
no_of_students=25
print(f"Your age is {age} years old")
print(f"You are buying {quantity} items")
print(f"Your class has {no_of_students} students")


#Float
price=10.99
gpa=3.46
print(f"Price is {price}")
print(f"Your gpa is {gpa}")


# Boolean
is_student=True
print(f"Are you student? : {is_student} ")

if is_student:
    print("You are a student")
else:
    print("You are not a student")


for_sale=False
if for_sale:
    print("that item is available")
else:
    print("that item is not available")


# TypeCasting
# Process of converting a variable from one datatype to another
# <class 'str'>
# <class 'int'>
# <class 'float'>
# <class 'bool'>


names="Aresha Khalid"
print(type(names))
names=bool(names)
print(names)   #True

ages=22
print(type(ages))

ages=float(ages)
print(ages)  #22.0

cgpa=3.46
print(type(cgpa))

is_online=True
print(type(is_online))



# input()
# A function that prompts the user to enter data
# returns entered data as a string


name=input("Enter your name: ")
age=int(input("How old are you?"))
# age=int(age)
age=age+1
print(f"Hello {name}")
print("Happy Birthday!")
print(f"I am {age} years old")



# Exercise 1
# Rectangle Are Calc
length=float(input("Enter length: "))
width=float(input("Enter width: "))

Area=length*width
print(f"Area is {Area}")

# 2
# Shopping Cart Program
item=input("What would you like to buy? ")
price=float(input("What is the price ? "))
quantity=int(input("How many would you like to buy? " ))

total=price*quantity
print(f"Your Total is ${total}")