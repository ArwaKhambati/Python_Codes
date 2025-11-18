#list is array type data structure in python
l=[100,200,300,400,500]
a=['a','b','c','d','e']

print(l[0])
print(a[1])
print(l[2])     
print(a[3])
print(l[4]) 

l.append(600)  #add element at the end of the list
print(l[5])

def xyz(l):
    print(l[0])
    return l[0]

xyz([10, 20, 30, 40])
