
def grade():
    grade=int(input("Enter your grade: "))
    if grade <=100:
        if grade >= 90:
            print("A")
        elif grade >= 80:
            print("B")
        elif grade >= 70:
            print("C")
        elif grade >= 60:
            print("D")
        else:
            print("Fail")
    else:
        print('invalid grade')


for i in range(1,4):
    grade()