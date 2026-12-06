#4. Holiday Finder 2026
s=input()
d=int(s[:2])
m=int(s[3:])
days=[31,28,31,30,31,30,31,31,30,31,30,31]
if m<1 or m>12:
    print("invalid Date")
elif d<1 or d>days[m-1]:
    print("invalid Date")
else:
    td=0
    for i in range(m-1):
        td += days[i]
    td+=d
    week=["thursday","friday","saturday","sunday","monday","tuesday","wednesday"]
    index=(td-1) % 7
    if index==2 or index ==3:
        w="holiday"
    else:
        w= "working"
    print(week[index], "day", td, w)