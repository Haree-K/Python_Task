# class polymorphism:
#     def __init__(self):
#          self.name=input("Enter your name: ")
#          self.department=input("Enter your department: ")
#     def detail(self):
#         print(self.name)
#         print(self.department)
#
# poly=polymorphism()
# poly.detail()


#shape

class shape:
    def area(self):
        r=20;
        print("Area of shape",r)

class circle(shape):
    def area(self):
        r=20;
        print("Circumference of shape",3.14*r*r)

class rectangle(shape):
    def area(self):
        l=15
        b=20
        print("Rectangle of shape",l*b)

class square(shape):
    def area(self):
        s=10
        print("square of shape",s*s)

area= square()
area.area()