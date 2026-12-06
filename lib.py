##16 Library Late Fine
n=int(input())
total=0
for i in range(n):
    name,d1,d2=input().split()
    d1=int(d1)
    d2=int(d2)
    if d2<d1:
        print(name+": INVALID")
        continue
    d=d2-d1
    if d<=14:
        f=0
    elif d<=21:
        f=(d-14)*2
    else:
        f=7*2+(d-21)*5
    if f>100:
        f=100
    total+=f
    print(name+": "+str(d)+" days, fine "+str(f))
print("Collected: "+str(total))