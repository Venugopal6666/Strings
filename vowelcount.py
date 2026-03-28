s='venugopal'
def isvowelcount(s):
    vowel='AEIOUaeiou'
    v_count=0
    for ch in s:
        if ch in vowel:
            v_count=v_count+1
    return v_count
res=isvowelcount(s)
print(res)
