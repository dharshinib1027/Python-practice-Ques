#2.Dark Street
s=input()
index=0
c=0
m=0
si=0
msi=0
for i in s:
    if i=='0':
        if c==0:
            si=index+1
        c+=1
        if c>m:
            m=c
            msi=si
    else:
        c=0
    index+=1
print(m,msi)
        