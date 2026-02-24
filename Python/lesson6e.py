# exception handling
marks = 80


try:
    divide = marks / 2
    print(divide)
except Exception as e:
    print("Exception cought",e)
else:
    print("The code is working nicely")
finally:
    print("The program is finished")