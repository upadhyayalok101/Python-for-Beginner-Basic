# Python Input
# name = input("Enter your name: ")
# print("Hello, {name}!")
# age = int(input("Enter your age: "))
# split() - splits the data from whitespace

x, y = input("Enter two numbers separated by space: ").split()
print (f"First: {x}, Second: {y}")

x = int(x)
y = int(y)
print("Sum is: ",x + y)