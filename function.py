password = []
'''
def password_generators():
	words = input("enter password: ")
	number = int(input("enter numbers: "))
	word_number = words +str(number)
	nw_word_num = word_number[1::2]
	print(nw_word_num)

password_generators()
'''
'''
def user_name_generator():
	username = input("Enter YOur Name: ")
	user_phone_number = int(input("Enter Phone number: "))
	user_name_concat = username + str(user_phone_number)
	user_name = user_name_concat[1::2]
	print(user_name)

user_name_generator()
'''
'''
name = "Pamson"
def greet(name):
	print("good afternoon sir", name)

greet(name)
'''
def is_palindrome(num):
    str_num = str(num)
    if str_num == str_num[::-1]:
        print(f"{num} is a palindrome")
    else:
        print(f"{num} is not a palindrome")

is_palindrome(121)
is_palindrome(123)


num = 121
original = str(num)
reversed_num = original[::-1]

if original == reversed_num:
    print(f"{num} is a palindrome")
else:
    print(f"{num} is not a palindrome")


