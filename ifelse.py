number1 = int(input("Enter a number1: "))
number2 = int(input("Enter a number2: "))
number3 = int(input("Enter a number3: "))
if number1 > number2 and number1 > number3:
    print("The number1 is greater")
elif number2 > number1 and number2 > number3:
    print("The number2 is greater")
else:
    print("The number3 is greater")


course=input("Enter a course: ")
if(course != "Mern stack"):
    print("success")
else:
    print("fail") 