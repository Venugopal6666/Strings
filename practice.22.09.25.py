#given string palindrome or not:
'''
s='radar'
output=''
for i in s:
    output=i+output
if output==s:
    print('palindrome')
else:
    print('not palindrome')
'''
#method 2:
'''
s='radart'
output=s[::-1]
if output==s:
    print('palindrome')
else:
    print('not palindrome')
'''
#find length of a string
'''
s='venugopal'
count=0
for i in s:
    count=count+1
print(count)
'''
#converting into upperletters:
'''
s='venugopal'
res=s.upper()
print(res)
'''
#converting into lowerletters:
'''
s='VENUGOPAL'
print(s.lower())
'''
#concatinating 2 strings;
'''
s1='venu'
s2='gopal'
print(s1+s2)
'''
#check chatacher exits or not:
'''
s='venugopal'
key='r'
if key in s:
    print('key is existing')
else:
    print('key is not existing')
'''
#print first letter and last letter in string:
'''
s='venugopal'
res=s[0:1]
output=s[-1:]
print(res)
print(output)
'''
#method 2:
'''
s='venugopal'
output=''
for i in s:
    if i==s[-1:]:
        print('last element',i)
    elif i==s[0:1]:
        print('first element',i)
'''
#given string replacing a characher:
'''
s='venugopal'
res=s.replace('v','b')
print(res)
'''

#count one character count in string:
'''
s='venugopaleeee'
element='e'
count=0
for i in s:
    if element==i:
        count=count+1
print(count)
'''
#occurance of a element:
'''
s='venugopal'
output={}
for i in s:
    output[i]=s.count(i)
print(output)
'''
#first letter captilized in string:
'''
s='venugopal'
output=''
for i in s:
    if i==s[:1]:
        res=s[:1].upper()
    else:
      output=output+i
print(res+output)
'''
#display your name:
'''
s='venugopal'
print(s)
'''
#count the consonants without spaces:
'''
s='venu gopal'
vowels='AEIOUaeiou'
count=0
for i in s:
    if i not in vowels and i not in ' !@#$%^&1234567890':
        count=count+1
print(count)
'''
#word counting in string:
'''
s= 'venugopal is good student
and he is dong is good'
x=s.split()
count=0
for word in x:
    count=count+1
print(count)
'''
#longest word in string:
'''
s='  noooccuiac kjndjn wnedno ndoe'
def islong(l):
    x=l.split()
    for i in range(0,len(x)):
        for j in range(i+1,len(x)):
            if len(x[i])>len(x[j]):
               print(x[i])
res=islong(s)
print(res)
'''
'''
#removing duplicates:
s='banana'
print(''.join(set(s)))

s='banana'
output=[]
for i in s:
    if i not in output:
        output.append(i)
print(''.join(output))
'''
#printing a string with out speactial chars and spaces:
'''
s='venu gopal is good student'
spetial=' !@#$%^&1234567890'
output=[]
for i in s:
    if i not in spetial:
        output.append(i)
print(''.join(output))
'''
#occurence of a string
'''
s='venugopal is good student'
output={}
for i in s:
    output[i]=s.count(i)

print(output)
'''
#check anagram:
'''
s='lisent'
if len(set(s))^len((s))==0:
    print('anagram')
else:
    print('not anagram')
'''
'''
s=' i am hear'
output=''
for i in s:
    output=i+output
print(output)
'''
'''
s='banana'
output={}
for i in s:
    output[i]=s.count(i)
print(output)
'''















