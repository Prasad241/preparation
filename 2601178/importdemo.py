import moduledemo as md

md.greetings("Prasad","22")

a=md.person1["name"]
print(a)

#Using Built-in Functions
import platform

x=platform.uname()
print(x)

#Using dir Function
b=dir(platform)
print(b)

#Import from Module

from moduledemo import greetings

print(greetings("Chinmay",22))


