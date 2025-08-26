import re
count=0
ptrn=re.compile(input('enter a pattern to find '))#creating the pattern object
matcher=ptrn.finditer(input('enter the source to find the pattern in it'))#creating the matcher object
print(matcher)
print(type(matcher))

for match in matcher:
    print(match)
    print('matcher is available in index position :',match.start())
    print(match.group())
    print(match.end())
    count+=1

print('total occurances:',count)