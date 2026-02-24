# nested if statements
age = 10

if age > 18:
    if age < 35:
        print("You belong to the youth group")
    else:
        print("You are an adult ")
else:
    print("You are a child")    

# Three levels of nesting
score = 85
attendance = 90
submitted = False

if score >= 60:
    if attendance >= 80:
        if submitted:
            print("pass with good standings")
        else:
            print("Pass but with missing assignments")
    else:
       print("Pass but low perfomance")
else:
    ("Fail")
