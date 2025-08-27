#this a type of function that perform a task, it basically tide to printing on the terminal and its limited in term of usage.
'''
def greet(first_name, last_name):

	print(f"Hi {first_name} {last_name}")
	print("welcome aboard")

greet("Lere", "Dakshak")


#this is a function that calculate and return a value. it can either print on the terminal or use the in-built open function to write to a file.
    
def get_greeting(name):
	return f"Hi {name}"
message = get_greeting("Lere")
print(message)
open("content.txt", "w")
file.write(message)

'''
'''
def add():
	user_first = int(input("enter number"))
	user_second = float(input("enter second number"))
	result = user_first + user_second
	print(result)

add()
'''
'''
def multiply(a, b):

    result = a * b
    print("The result is:", result)

user_first = float(input("Enter first number: "))
user_second = float(input("Enter second number: "))
multiply(user_first, user_second)

'''
'''
def increment(number, by):
	return number + by

result = increment(2,1)
print(result)
'''
'''
def multiply(*numbers):
	total = 1
	for number in numbers:
		total *= number
	return total
print(multiply(2,3,4,5)) 
'''

def fizz_buzz(input):
	if (input % 3 ==0) and (input % 5 ==0):
		return "fizzbuzz"
	if input % 3 == 0:
		return "Fizz"
	if input % 5 == 0:
		return "buzz"
	return input
print(fizz_buzz(3))
print(fizz_buzz(5))
print(fizz_buzz(15))

