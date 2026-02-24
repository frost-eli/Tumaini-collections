# if statement
number = 10
# These are the comparison operators

if number > 0:
    print("number is positive")

    # less than operator
if number < 18:
    print("you are young")

    # less than or equal to
if number <=18:
    print("you are still young")

    # greater than or equal to
if number >=5:
    print("You are nolonger a baby")

    # not equal to
if number !=40:
    print("you are not old")

    # equal to
if number == 10:
    print("they are equal")

# logical operators
# and operator
num1 = 10
num2 = 20
if num1 <= number and num2 >= number:
    print("Both num1 and num2 are true compared to number")

if num1 < number and num2 ==number:
    print("Both num1 and num2 are false compared to number") 

# or operator
if num1 <=number or num2 == number:
    print("The final output is true")   

if num1 <= number or num2== number:
    print("The final output is true compared to number 2")

# not operator
if not(num2<number):
    print("This prints if the statement is true") 
    
if not(num2>number):
    print("This prints if the statement is true") 