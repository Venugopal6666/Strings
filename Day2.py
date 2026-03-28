'''
s='aaabbc'
#output=3a2b1c
e=''
for i in range(len(s)):
    c=0
    for j in range(len(s)):
        if s[i]==s[j]:
            c+=1
    if s[i] not in e:
        e=e+str(c)+s[i]
print(e)
'''
'''
l=[2,2,1,1,2,2,2]
n=len(l)/2
for i in l:
    if l.count(i)>n:
        print(i)
        break
'''
def isfun(n):
    for i in range(2,n//2+1):
        if n%i==0:
            return False
    return True
isfun(7)
out={}
a=[2,2,3,4,5,5,5]
for i in a:
    if isfun(i)==True:
        out[i]=out.get(i,0)+1
print(out)
