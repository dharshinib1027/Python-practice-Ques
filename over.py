#5.over by over
l=list(input().split())
r=0
t=0
b=0
w=0
o=1
for i in l:
    if i.isdigit():
        r+=int(i)
        t+=int(i)
        b+=1
    elif i.lower()=="wd" or i.lower()=="nb":
        r+=1
        t+=1
    elif i=="W":
        w+=1
        b+=1
    if b==6:
        print("Over "+str(o)+": "+str(r)+" runs, Score "+str(t)+"/"+str(w))
        r=0
        b=0
        o+=1
if b>0:
    print("Over "+str(o)+" ("+str(b)+" balls): "+str(r)+" runs, Score "+str(t)+"/"+str(w))