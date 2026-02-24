# functions with parameters
def greet(name):
    print("hi", name)
    print("Goodmorning",name)
greet("Tourist")
    
# 2nd function
def add(num1, num2):
    answer = num1 + num2
    print("The addition is",answer)
add(20,10)

# 3rd function
def subtraction(num1, num2):
    answer = num1 - num2
    print("The subtraction is",answer)
subtraction(20,10)
subtraction(200,100)

# area of rectangle with parameters length and width

def multiplication_rectangle(l,w):
    answer = l * w
    print("the area is",answer)
multiplication_rectangle(7,7)

# BMI - body maa index
def bmi(weight,height):
    answer = weight / (height * height)
    print("My bmi is", answer)
bmi(53, 1.5)