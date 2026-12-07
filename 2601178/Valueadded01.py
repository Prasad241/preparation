import ctypes
from ctypes import py_object 

a="Hello"
address1=id(a)
print(address1)

a+="world"
address2=id(a)
print(address2)

c="Hello"
address3=id(a)
print(address3)

print(f"Value Store in Address1 is:{ctypes.cast(address1, py_object).value}")