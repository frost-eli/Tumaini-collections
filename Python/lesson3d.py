# students marks using conditional statements
marks = 60

if marks < 30 :
    print("low expectation")
elif marks >= 30 and marks <40:
    print("approaching expectations")
elif marks >= 40 and marks < 70:
    print("meeting expectations")
else:
    print("exceeding expectations")
# question
# given age 20, if less than 10 say you are in primary classes
# if age is more than 12 and less than 15 print you are in junior
# if age is more than 15 but less than 19 print you are a senior
# if age is greater than 19 say you are in collage
age = 11
if age <= 10:
    print("you are in primary")
elif age >= 11 and age <15:
    print("you are in junior")
elif age >=15 and age <19:
    print("you are in senior")
else:
    print("you are in collage")
