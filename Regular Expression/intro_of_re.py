# to implement regular expression first we have to import regular expression module in python
import re

ptrn=re.compile('hello welcome to regural expression concept')# compile() is a method in re module
               #compile() method convert the searchable keyword into regex object (regular expression object)
print(type(ptrn))#<class 're.Pattern'>
