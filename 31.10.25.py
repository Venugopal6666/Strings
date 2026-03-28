'''
s='venugopal hai'
y=s.split()
print(y)
'''
'''
s='venu'
s1='gopal'
print(s+s1)

n='venugopal'
#print(f' iam 22 years old and my name is {n}')
print(n.capitalize())
'''
'''
s='HIVENUGOPAL 123adkdb'
print(s.capitalize())
print(s.casefold())
print(s.count('V'))
print(s.isalpha())
print(s.isascii())
'''
'''
print(10>9)
print(10<9)
print(10==9)
print(10==10)
'''
#print(bool(''))
#print(bool('true'))
#print(bool([12]))
#print(bool([]))
'''
x=[1,2,3,4]
x.insert(2,2)
x.remove(3)
print(x)
'''
x=[1,2,3,4,1,2,3,4]
output=[]
for i in x:
    if i not in output:
        output.append(i)

print(output)
print(list(set(x)))
