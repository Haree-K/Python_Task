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
student(empid=102,name="prithiv",course="python")

for i in range(1,50):
    if(i%3==0 and i%5==0):
        print("Busfiss")
    elif(i%3==0):
        print("Bus")
    elif(i%5==0):
        print("fiss")
    else:
        print(i)
