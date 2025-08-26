class A:pass
class B(A):pass
class C(A):pass
class D(B,C):pass
print(A.mro()) #MRO-Method Resolution Order the order it follows to execute
print(B.mro())
print(C.mro())
print(D.mro())