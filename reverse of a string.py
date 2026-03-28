s='venugopal velpula'
def isreverse(s):
    reverse=''
    for i in s:
        reverse=i+reverse
    return reverse
res=isreverse(s)
print('reverse of a string is',res)
