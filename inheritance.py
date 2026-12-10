class Employee:
    def __init__(self):
        self.name=""
        self.salary=""
        self.department=""
        self.email=""
        self.address=""
    def welcome(self):
        print(self.name,"Welcome to the team")

class Development(Employee):
    def __init__(self):
        super().__init__()
        self.department="Web developer"
    def detail(self):
        self.name=input("Enter your name: ")
        self.email=input("Enter your email address: ")
        self.address=input("Enter your address: ")
        self.salary=input("Enter your salary: ")
        print(self.department,self.name,self.email,self.address,self.salary)

dev=Development()
dev.welcome()
dev.detail()


