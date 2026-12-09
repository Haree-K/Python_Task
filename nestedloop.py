# swap descending order
mark=[12,53,25,63,47,75,35,57,86,79,78]
for i in range(0,len(mark)):
    for j in range(i+1,len(mark)):
        if(mark[i]<mark[j]):
            temp=mark[i]
            mark[i]=mark[j]
            mark[j]=temp

print(mark)

def fre_check():
    msg="python is easy language python is easy syntax"
    msg=msg.lower().split(" ")
    count={}
    for word in msg:
        if(word in count):
            count[word]+=1
        else:
            count[word]=1
    print(count)

fre_check()

def fre_letter():
    msg="python is easy language python is easy syntax"
    count={}
    for word in msg:
        if(word in count):
            count[word]+=1
        else:
            count[word]=1
    print(count)

fre_letter()

def empcheck():
    emp=['hari','aswin','aknesh','hari','arun','hari','aswin','arun']
    count={}
    for word in emp:
        if(word in count):
            count[word]+=1
        else:
            count[word]=1
    print(count)

empcheck()


