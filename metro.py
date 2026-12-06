#19 – Metro Smart Card
bal=int(input())
trip=int(input())
done=0
blocked=0
spent=0
for i in range(trip):
    s,e,h=map(int,input().split())
    station=abs(s-e)
    fair=0
    if 8<=h<=10 or 17<=h<=19:
        peak=5
    else:
        peak=0
    fair=10+(station*2)+peak
    if bal>=fair:
        bal-=fair
        spent+=fair
        done+=1
    else:
        blocked+=1

print("Done:",done)
print("Blocked:",blocked)
print("Spent:",spent)
print("Balance:",bal)