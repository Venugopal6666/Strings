#Convert lowercase to uppercase without using upper()
'''
s='venugopal'
o=''
for i in s:
    code=ord(i)
    if code>=96 and code<=122:
        o=o+chr(code-32)
    else:
        o=o+i
print(o)
'''
#Check string rotation
'''
s='abcd'
k=2
print(s[k:]+s[:k])
'''
#Reverse words in a sentence
'''
s="I love python" #output: "python love I"
l=s.split()
out=''
for i in l:
    out=i+out
print(' '.join(out))
'''
