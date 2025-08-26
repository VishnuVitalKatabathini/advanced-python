import time


def fibonnaci():
    a=0
    b=1
    while True:
        yield a
        a,b=b,a+b #this is same as swapping or looks like this a,b=(b,a+b)
        #or temp1=a
        #temp2=a+b
        # a=temp1
        # b=temp2
        #note this will not work like this a=b ,b=a+b
        #a,b=b,a+b and a=b,b=a+b is completely different


fib=fibonnaci()

for i in fib:
    if i<1000:
        print(i)
    else:
        break


