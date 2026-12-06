#9 Proxy Attendance
n=int(input())
l=list(map(int,input().split()))
s=[]
p=0
a=[]
for i in l:
    if i<1 or i>n or i in s:
        p+=1
    else:
        s.append(i)
for i in range(1,n+1):
    if i not in s:
        a.append(str(i))

if len(a)==0:
    print("Absent: none")
else:
    print("Absent: "+" ".join(a))

print("Proxy: "+str(p))