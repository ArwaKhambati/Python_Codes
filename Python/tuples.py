l=[1,2,3,4,5] #this is a list and muutable
t=(1,2,3,4,5) #this is a tuple and immutable

l.append(6) #list can be modified
#t.append(6) #tuple cannot be modified, this will raise an AttributeError

print(l)
print(t)    