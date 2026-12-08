Names=['Hari','prithiv','vasan','arun','arasu']
# print(Names)
# print(len(Names))
# Names.append('levon')
# print(Names)
# Names.extend(['hamith','surendhar','sentamil'])
# print(Names)
# print(Names[-1])
# print(Names[::-1])
# Names.insert(2,"gokul")
# print(Names)
# Names.remove("vasan")
# print(Names)
# Names.pop(2)
# print(Names)
# Names.clear()
# print(Names)
# print(Names.index('arun'))
# Names.sort()
# Names.reverse()
# namescopy=Names.copy()
# print(namescopy)
# print(Names)


# list comprehension
num=[1,2,3,4,5,6,7,8,9,10]
# for i in num:
#     if(i%2==1):
#         print(i*i)

[print(i*i) for i in num if i%2==0]


