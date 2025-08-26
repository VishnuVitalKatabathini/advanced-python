#here we are going to show how performance is increased using the generator concept

from random import *
import time

#first working with the normal programming which stores the output of all results
names=['vishnu','prasad','laxman','kesav','ravi','ramudu','krishnudu']
subjects=['ml','ai','stm','flat','cn','os','dbms','daa']

print('-----------------------------------by normal programming approach---------------------------------------------')
def students_result(num):
    result=[]
    for i in range(num):
        info={'id':num,'name':choice(names),'subject':choice(subjects)}
        result.append(info)

    return result

t1=time.time()
students=students_result(10000000)
# for i in students:
#     print(i)
t2=time.time()
print('time taken by normal program =',t2-t1)

#now the same function we are programming using the generator concept

print('----------------------------------------by using the generator concept ----------------------------------------')
def students_result2(num):
    for i in range(num):
        info={'id':i,'name':choice(names),'subject':choice(subjects)}
        yield info


t3=time.time()
students=students_result2(10000000)
# for i in students:
#     print(i)
t4=time.time()
print('time taken by implementing generator =',t4-t3)


print('time taken by normal program =',t2-t1)