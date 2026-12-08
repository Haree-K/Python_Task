# for i in range(1,11):
#     print(i)
#
# def game():
#     status= "not win"
#     while status!="win":
#         status=input("please enter your choice ")
#     else:
#         print("you win")
#
#
# game()

def newjoin():
    mem = input("enter are your new member: ")
    while mem == "no":
        print("course not access")
        mem= input("enter are your new member:  ")
    else:
        print("course  access")

newjoin()