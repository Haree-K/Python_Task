# def passwordcheck(username="admin" , password="12345"):
#     if password == "login123" :
#         print("login success")
#     elif password == "download123":
#         print("download success")
#     elif password == "fileopen123":
#         print("file open success")
#     else:
#         print("invalid password ")
#
# username=input("enter your username: ")
# code=input("enter your code: ")
# passwordcheck(username,code)

def add(*args):
    print(sum(args))
add(1,2,3,4)


def student(**kwargs):
    print(kwargs)
student(empid=101,name="Hari",course="java")