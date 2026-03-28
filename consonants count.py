s='venugopal'
vowel='AEIOUaeiou'
count=0
for i in s:
    if i not in vowel:
        count=count+1
print(count)
