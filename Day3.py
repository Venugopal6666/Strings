'''
s='rajesh chala man chodu'
y=s.split()
o=''
for i in range(len(y)):
    if i == len(y)-1:
        o=o+y[i]
    else:
        o=o+y[i]+'-'
print(o)
'''
s=['ea','aeasd','teda','t','taswean','bat','dbdd']
'''
out={}
for i in s:
    k=''.join(sorted(i))
    if k not in out:
        out[k]=[i]
    else:
        out[k].append(i)
print(out)
'''
out={}
for i in s:
    l=len(i)
    out[l]=out.get(l,0)+1
print(out)
