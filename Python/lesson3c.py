# if -elif-else statements

number = -10
if number >0:
    print("positive number")
elif number == 0:
    print("The number is zero")
else:
    print("The number is negative")

# comparison operators
# greater than or equal to and less than or equal to

if number >= 0:
    print("The number is positive")
elif number< 0:
    print("This is a negative number")
else:
    print("This is not a number")

# logical operators
# And and Or operators
num1 = 20
num2 = 20
if number >= num1 and num2 >= number:
    print("Both conditions return true")
elif num1 <= number or num2 == number:
    print("There is a true condition")
else:
    print("They are both false conditions")