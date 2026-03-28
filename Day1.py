'''
String lo count substring occurrences.
'''
#String lo shortest word find cheyadam
'''
s='venu gopal velpula is ajjs good man'
y=s.split()
m=0
for i in range(len(y)):
    for j in range(i+1,len(y)):
        if len(y[i])<len(y[j]):
            m=y[i]
print(m)
'''
#String lo sentence reverse cheyadam.
'''
s='venu gopal velpula is ajjs good man'
y=s.split()
l=[]
for i in y:
    l.append(i[::-1])
print(' '.join(l))
'''
#String lo remove vowels.
'''
s='venugopal'
e=''
for i in s:
    if i not in 'AEIOUaeiou':
        e=e+i
print(e)
'''
#String lo replace spaces with '-'.
'''
s='venu gopal id as'
l=''
y=s.split()
for i in range(0,len(y)):
    if i == len(y)-1:
        l=l+y[i]
    else:
        l=l+y[i]+'-'
print(l)
'''
#String lo remove consonants.
'''
s='venugopali'
e=''
for i in s:
    if i in 'AEIOUaeiou':
        e=e+i
print(e)
'''
#String lo remove duplicate characters (order maintain).
'''
s='mississippiv'
s1=''
for i in s:
    if i in s and i not in s1:
        s1=s1+i
print(s1)
'''
#String lo word frequency find cheyadam.
'''
s='Hi good morning i am venugopal nice to meet you'
y=s.split()
o={}
for i in y:
    o[i]=o.get(i,0)+1
print(o)
'''
#String lo each word reverse cheyadam.
'''
s='Hi good morning i am venugopal nice to meet you'
y=s.split()
l=[]
for i in y:
    l.append(i[::-1])
print(' '.join(l))
'''
#String lo title case convert cheyadam.
'''
s='Hi good morning i am venugopal nice to meet you'
title_text=s.title()
print(title_text)
'''
#longest substring in a string:
'''
s='ababd'
m=''
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if sub == sub[::-1]:
            if len(sub)> len(m):
                m=sub
print(m)                
'''
'''
s='color'
e=''
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub=s[i:j]
        if sub == sub[::-1]:
            if len(sub)<len(e):
                e=sub
print(sub)
'''
'''
String lo longest substring without repeating characters.
String lo string rotation check.
String lo remove minimum chars to make anagram.
String lo check pangram.
String lo ASCII based problems (upper ↔ lower).
String lo pattern matching (naive).
String lo check string is numeric or not (without methods).
'''
#String lo longest palindrome substring.
'''
s='ababba'
m=''
for i in range(len(s)):
    for j in range(i+1,len(s)):
        sub=s[i:j]
        if sub == sub[::-1]:
            if len(sub)>len(m):
                m=sub
print(m)
'''
#String lo string compression (aabcc → a2b1c2).
'''
s='aabcc'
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
#check givien two strings are anagrams or not
'''
s='silent'
s1='listen'
if sorted(s1)==sorted(s):
    print('Anagram')
else:
    print('Not Anagram')
'''
#String lo valid parentheses check.
s='{([])}'
def valid(s):
    stack=[]
    p={'}':'{',']':'[',')':'('}
    for i in s:
        if i in '{[(':
            stack.append(i)
        else:
            if len(stack)==0:
                return False
            elif stack[-1] == p[i]:
                stack.pop()
    return stack ==[]
res=valid(s)
print(res)
#most repeating word in a string
'''
s="I love  is python because python is powerful"
m=''
e=0
y=s.split()
for i in range(len(y)):
    c=0
    for j in range(len(y)):
        if y[i]==y[j]:
            c+=1
    if c>e:
        e=c
        m=y[i]
print(m)
'''
#most repeating character in a string:
'''
s='mississppi'
m=0
e=''
for i in range(len(s)):
    c=0
    for j in range(len(s)):
        if s[i]==s[j]:
            c+=1
    if c>m:
        m=c
        e=s[i]
print(e)
'''
#String lo longest word find cheyadam.
'''
s='i am venugopal i am from yarragudipadu'
y=s.split()
m=0
e=''
for i in y:
    if len(i)>m:
        m=len(i)
        e=i
print(e)
'''
'''
y='i am venugopal i am from yarragudipadu'
s=y.split()
e=0
m=''
for i in s:
    if len(i)>e:
        m=i
print(m)
'''
'''
s='aaabbc'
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
s=['eat','tea','tan','ate','nat','bat']
d={}
for i in range(len(s)):
    l=[]
    for j in range(len(s)):
        if sorted(s[i])==sorted(s[j]):
            l.append(s[j])
    if l not in l:
        d.append(l)
print(d)
'''
'''
s=['hi','hello','cat','dog','python']
o={}
for i in s:
    l=len(i)
    o[l]=o.get(l,0)+1
print(o)
'''
'''
s=['eat','tea','tan','ate','nat','bat']
o={}
for i in s:
    k=''.join(sorted(i))
    if k in o:
        o[k].append(i)
    else:
        o[k]=[i]
print(o)
'''
'''
s=['eat','tea','tan','ate','nat','bat']
o={}
for i in s:
    k=''.join(sorted(i))
    if k not in o:
        o[k]=[i]
    else:
        o[k].append(i)
print(o)
'''
'''
s=['eat','tea','tan','ate','nat','bat']
out={}
for i in s:
    k=''.join(sorted(i))
    if k not in out:
        out[k]=[i]
    else:
        out[k].append(i)
print(out)
'''
'''
s=['venu','venugopal','hi','hello','gopi','gopalvenu']
out={}
for i in s:
    l=len(i)
    out[l]=out.get(l,0)+1
print(out)
'''
'''
s='hi i am venugopal i am from andhra pradesh'
y=s.split()
print('-'.join(y))
'''
'''
s='hi i am venugopal i am from andhra pradesh'
y=s.split()
e=''
for i in range(len(y)):
    if i==len(y)-1:
        e=e+y[i]
    else:
        e=e+y[i]+'-'
print(e)
'''






























        
