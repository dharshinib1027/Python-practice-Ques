#1.The Lift Alarm
limit=int(input())
n=int(input())
l=[]
s=0
lift=0
c=0
for i in range(n):
    l.append(int(input()))
for j in l:
    if s+j<=limit:
        s+=j
        c+=1
    else:
        break
rem=n-c
if rem==0:
    print("all in",s)
else:
    print(str(c)+" "+str(s)+" "+"waiting"+" "+ str(n-c))