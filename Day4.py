#missing number
'''
l=[1,2,3,5,6]
s=l[0]
e=l[-1]
i=sum(range(s,e+1))
r=sum(l)
n=i-r
print(n)
'''
#sorting and adding group of anagrams
'''
s=['eat','tea','nat','ate','tan','bat','tab']
o={}
for i in s:
    k=''.join(sorted(i))
    if k not in o:
        o[k]=[i]
    else:
        o[k].append(i)
print(o)
'''
#finding strings length wise :
'''
l=['venu','venugopal','akka','hi','hello','gopalvenu']
o={}
for i in l:
    l1=len(i)
    o[l1]=o.get(l1,0)+1
print(o)
'''
#sorting the alphabetes:
'''
s='aaaabbbccd'
e=''
for i in range(len(s)):
    c=0
    for j in range(len(s)):
        if s[i]==s[j]:
            c+=1
    if s[i] not in e:
        e=e+s[i]+str(c)
print(e)
'''
'''
s='({[)}]'
def para(s):
    stack=[]
    p={')':'(',']':'[','}':'{'}
    for i in s:
        if i in '{[(':
            stack.append(i)
        else:
            if len(stack)==0:
                return False
            if stack[-1]==p[i]:
                stack.pop()
    return stack==[]
res=para(s)
print(res)
'''
'''
s = "{[()]}"

def para(s):
    stack = []
    p = {')':'(', ']':'[', '}':'{'}

    for i in s:
        if i in '{[(':
            stack.append(i)
        else:
            if len(stack) == 0:
                return False
            if stack[-1] == p[i]:
                stack.pop()
            else:
                return False

    return stack == []

res = para(s)
print(res)
'''
'''
s='(]{)'
def para(s):
    s1=[]
    p={')':'(','}':'{',']':'['}
    for i in s:
        if i in '{[(':
            s1.append(i)
        else:
            if len(s1)==0:
                return False
            if s1[-1]==p[i]:
                s1.pop()
    return s1==[]
res=para(s)
print(res)
'''
'''
l=[0,0,0,1,1,1,2,2,3,3,4,4]
l1=[]
c=0
for i in l:
    if i not in l1:
        l1.append(i)
for i in l1:
    c+=1
print(c)
'''
'''
l=[35,37,38,39,40]
s=l[0]
e=l[-1]
im=sum(range(s,e+1))
r=sum(l)
a=im-r
print(a)
'''
'''
l=[42,43,44,46,47]
s=l[0]
e=l[-1]
im=sum(range(s,e+1))
r=sum(l)
n=im-r
print(n)
'''
'''
l=[1,2,4,5,6]
s=l[0]
e=l[-1]
i=sum(range(s,e+1))
a=sum(l)
print(i-a)
'''
#missing number
'''
l=[46,47,48,50,51,52]
for i in range(len(l)-1):
    if l[i+1]-l[i]!=1:
        print(l[i]+1)
'''
#valid or balanced paranthesis:
'''
s='{[()]}{)'
def valid(s):
    stack=[]
    pair={'}':'{',']':'[',')':'('}
    for i in s:
        if i in '{[(':
            stack.append(i)
        else:
            if len(stack)==0:
                return False
            elif stack[-1]==pair[i]:
                stack.pop()
    return stack==[]
res=valid(s)
print(res)
'''
#sorting group of anagrams:
'''
s=['eat','tea','nat','ate','tan','bat','tab']
out={}
for i in s:
    k=''.join(sorted(i))
    if k not in out:
        out[k]=[i]
    else:
        out[k].append(i)
print(out)
'''    
    




















