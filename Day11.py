#Replace all spaces with special character
'''
s="i love python"
print(s.replace(' ','@'))
'''
'''
s="i love python"
for i in s:
    if i == ' ':
        print(s.replace(i,'@'))
        break
'''
#Longest substring longest palindrome
'''
s="abcabcbb"
e=''
for i in range(len(s)):
    for j in range(i+1,len(s)):
        sub=s[i:j]
        if sub in s[::-1]:
            if len(sub)>len(e):
                e=sub
print(e)
'''
'''
s='abcabcbb'
e=''
for i in range(len(s)):
    m=''
    for j in range(i,len(s)):
        if s[j] not in m:
            m=m+s[j]
        else:
            break
    if len(m)>len(e):
        e=m
print(e)
'''
'''
from itertools import permutations
s='abc'
for i in permutations(s):
    print(''.join(i))
    
'''
#Permutations of a string:
'''
s='abc'
for i in range(len(s)):
    for j in range(len(s)):
        for k in range(len(s)):
            if i!=j and j!=k and k!=i:
                print(s[i]+s[j]+s[k])
'''
#Check valid parentheses
'''
s="({[]})"
'''
'''
import requests
get='http://127.0.0.1:8000/api/getemployeeapi/'
res=requests.get(get)
print(res.json())
'''
n=int(input('enter a number'))
c=0
for i in range(1,n+1):
    if n%i==0:
        c+=1
if c==2:
    print('prime')
else:
    print('not prime')





























