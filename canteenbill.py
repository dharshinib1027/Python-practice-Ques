#15. College Canteen Bill
l=input().upper().split()
code=["T","C","S","V","P"]
items=["Tea","Coffee","Samosa","Vada","Puff"]
price=[10,15,12,8,20]
invalid=0
total=0
for i in range(5):
    qty=0
    for j in l:
        if j==code[i]:
            qty+=1
    if qty>0:
        amt=qty*price[i]
        total+=amt
        print(items[i]+" x "+str(qty)+" = "+str(amt))
for i in l:
    if i not in code:
        invalid+=1

print("Invalid codes: "+str(invalid))
print("Total: "+str(total))