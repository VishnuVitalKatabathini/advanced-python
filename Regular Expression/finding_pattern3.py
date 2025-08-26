#we can search the all the alphanumeric characters or alphabets or digits ...etc
#[abc]->can be searched either a or b or c
#[^abc]->can be searched except  a and b and c
#[a-z]->can be searched any lower case alphabet characters
#[A-Z]->can be searched any upper case alphabet characters
#[a-zA-Z]->can be searched any alphabet characters
#[0-9]->can be searched any digits
#[a-zA-Z0-9] -> can be searched any alphanumeric characters
#[^a-zA-Z0-9]-> can be searched except  any alphanumeric characters

import re
matcher=re.finditer('[a-zA-Z0-9]','a@19bcdsQAs32')
for m in matcher:
    print(m.start(),'->',m.group())



#predefined character  classes
#\s--> to search for space character
#\S--> to search for except space character(other than space character)
#\d--> to search for digits([0-9])
#\D--> to search for except digits ([^0-9])
#\w --> to search for words(alphanumeric characters) ([a-zA-Z0-9])
#\W --> to search for except words(alphanumeric character) ([^a-zA-Z0-9])
# .  --> to search for every character
print('------------------')

matcher2=re.finditer("\w+","helo welcome to python ")
for i in matcher2:
    print(i.group(),end=' ')