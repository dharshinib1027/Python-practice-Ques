#17 Result with Grace Marks
n=int(input())
top=""
mt=-1
for i in range(n):
    l=input().split()
    name =l[0]
    marks=list(map(int,l[1:]))
    c=0
    for j in marks:
        if j<35:
            c+=1
    grace=False
    if c==1:
        for j in range(5):
            if marks[j]< 35:
                if marks[j]>=30:
                    marks[j]=35
                    grace=True
    total=sum(marks)
    if c==0:
        result="PASS"
    elif c== 1 and grace:
        result="PASS (grace)"
    else:
        result="FAIL"
    print(name+": total "+str(total)+", "+result)

    if result!="FAIL":
        if total>mt:
            mt= total
            top=name

if mt==-1:
    print("topper: none")
else:
    print("topper: "+top)
    