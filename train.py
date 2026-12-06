#10. Balancing the Train
n=int(input())
s=[]
summ=0
for i in range(n):
    s.append(int(input()))
summ=0
for i in s:
    summ+=i
if summ%n==0:
    avg=summ//n
    bal=0
    move=0
    for i in s:
        bal+= i-avg
        move+= abs(bal)
    print(move)
else:
    print(-1)
