class Test:
    count=0
    def __init__(self):
        self.x=20
        Test.count+=1
    @classmethod
    def get_total_objects_created(cls):
        print('total objects created =',cls.count)

    def instance_method(self):
        print(self.x)


t=Test()
t.get_total_objects_created()
t2=Test()
t2.get_total_objects_created()
t3=Test()
t.get_total_objects_created()

Test.get_total_objects_created()
Test.instance_method()#since this is a instance method we cannot call it by classname. And it will give the error
#note:- we can only call classmethods and staticmethods  by using the classname or object reference
# but we cannot call instance method other than the object reference
