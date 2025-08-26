class Nested_methods_Ex:
    def method1(self):
        def inner_method(a,b):
            print('sum=',a+b)
            print('product=',a*b)

        inner_method(20,30)
        inner_method(3,78)

t=Nested_methods_Ex()
t.method1()
#this is an example of nested method

