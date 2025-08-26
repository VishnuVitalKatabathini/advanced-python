#another code for the same but it is some what different

import re
count=0
matcher=re.finditer(input('enter the patter to search'),input('enter the source to make searchable'))
for match in matcher:
    print('matched patter {} at ({},{}) in the source'.format(match.group(),match.start(),match.end()))
    count+=1

print('total occurrences ',count)