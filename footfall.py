#8. Rising Footfall
n=int(input())
s=[]
c=1
for i in range(n):
    s.append(int(input()))
l=0
r=1
mc=1
si=0
index=1
while r<n:
    if s[r]>s[l]:
        c+=1
        if c>mc:
            mc=c
            index=si+1
    else:
        c=1
        si=r

    l+=1
    r+=1
print(mc,index)