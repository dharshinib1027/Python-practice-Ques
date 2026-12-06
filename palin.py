#3. Odometer Palindrome
n=int(input())
for i in range(n):
    m=int(input())
    c=0
    while True:
        m=(m+1) % 1000000
        c+=1
        s=str(m)
        while len(s)<6:
            s='0'+s
        rev = ""
        for j in range(5, -1, -1):
            rev+=s[j]
        if s==rev:
            print(s, c)
            break