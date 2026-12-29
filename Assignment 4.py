# Que 1.Ans:
# class Rectangle:
#     def __init__(self, length, breadth):
#         self.length=length
#         self.breadth=breadth

#     def area(self):
#         return self.length*self.breadth


# Creating an object
# r1=Rectangle(20,10)

# Calculating area
# print("Area of Rectangle:", r1.area())


# Que 2.Ans:
# In Python, if __name__== '__main__': is used to check whether a program is running directly or being imported into another file.
# Purpose of if __name__== '__main__':
# i. It prevents unwanted code execution.
# ii. It helps to organize the program.
# iii. It allows us to run code only when the file is executed directly.
# Example:
# def welcome():
#     print("Welcome Adarsh Singh Rajput")

# if __name__ == '__main__':
#     welcome()


# Que 3.Ans:

# year=int(input("Enter year: "))

# if year%4== 0:
#     print("Leap Year")
# else:
#     print("Not a Leap Year")


# Que 4.Ans:
# Keyword arguments are arguments that we pass to a function by using the parameter name. 
# In this, we don't need to remember the order of arguments like positional arguments.
# Eg:
# def student(name,age):
#     print(name)
#     print(age)

# student(age=18, name="Adarsh")


# Que 5.Ans:

# numbers=set()

# n =int(input("How many numbers do you want to enter? "))

# for i in range(n):
#     num=int(input("Enter number: "))

#     if num > 0:
#         numbers.add(num)

# if len(numbers) > 0:
#     print("Largest number:", max(numbers))
#     print("Smallest number:", min(numbers))
#     print("Sum:", sum(numbers))
# else:
#     print("No valid positive numbers entered.")



# Que.6.Ans:
# from collections import deque

# Stack using list
# stack=[]

# stack.append(10)
# stack.append(20)
# stack.append(30)

# stack.pop()

# print("Stack:", stack)

# Queue using deque
# queue =deque()

# queue.append(10)
# queue.append(20)
# queue.append(30)

# queue.popleft()

# print("Queue:", queue)

# Difference between LIFO and FIFO:
# 1. LIFO (Last In First Out): The element inserted last is removed first. It is used in Stack.
# 2. FIFO (First In First Out): The element inserted first is removed first. It is used in Queue.


# Que.7.Ans:
# name = input("Enter student name: ")
# age = int(input("Enter student age: "))
# marks = float(input("Enter marks: "))

# print("Name:", name)
# print("Age:", age)
# print("Marks:", marks)

# print("Name data type:", type(name))
# print("Age data type:", type(age))
# print("Marks data type:", type(marks))

# print("Uppercase name:", name.upper())
# print("Lowercase name:", name.lower())

# print("Age after 5 years:", age + 5)



# Que.8.Ans:
# Memory management in Python is the process of allocating and managing memory for storing variables and objects while a program is running.

# Python automatically manages memory, so we don't need to allocate or free memory manually.

# Stack Memory:
# Stack memory stores function calls and local references.
# It works in a Last In,First Out (LIFO) manner.
# It is managed automatically by Python.

# Heap Memory:
# Heap memory stores objects and data created during program execution.
# Objects like lists, strings and dictionaries are stored in heap memory.
# Python manages heap memory automatically.
# Eg:
# def show():
#     a =10
#     b =20
#     c =[1, 2, 3]

#     print(a + b)
#     print(c)

# show()

# Here,
# a and b are local variables that refer to integer objects.
# c refers to a list object stored in heap memory.
# The function call is managed using the call stack.
# Python automatically manages memory when the function finishes.


# Que.9.Ans:
# Inheritance is an important concept of OOP in Python. It allows one class to use or inherit the properties and methods of another class.

# 1.Single Inheritance:
# When one child class inherits from one parent class, it is called single inheritance.

# 2.Multiple Inheritance:
# When one child class inherits from two or more parent classes, it is called multiple inheritance.

# 3.Multilevel Inheritance:
# When a class inherits from another child class, it is called multilevel inheritance.

# When a class has methods with the same name but different parameters, it is called method overloading ,whereas
# When a child class defines a method with the same name as the parent class method, it is called method overriding.


