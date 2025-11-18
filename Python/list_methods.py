a =[1,2,3,4,5]
b=[4,5,6,7,8]   

c=a+b
print(c)  # [1, 2, 3, 4, 5, 4, 5, 6, 7, 8] concatenation of two lists

# list methods
s='Sunday Monday Tuesday Wednesday Thursday Friday Saturday'
z=s.split()  # split string into list of days
print(z)  # ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

if 'Monday' in z:
    print("Monday is present in the list")  # check if 'Monday' is in the list
else:
    print("Monday is not present in the list")

for day in z:
    print(day)  # iterate through the list and print each day

q=[99, 23, 45, 67, 12, 89, 23]
q.sort() # sort the list
print(q)  # [12, 23, 45, 67, 89, 99] sorted list
q.reverse() # reverse the list
print(q)  # [99, 89, 67, 45, 23, 12] reversed list
print(q.count(23)) # 1 count occurrences of 23
print(q.index(45)) # 3 index of first occurrence of 45
print(len(q)) # 6 length of the list
print(min(q)) # 12 minimum value in the list
print(max(q)) # 99 maximum value in the list

def ascend_sort(lst):
    lst.sort()
    return lst
print(ascend_sort([34, 12, 5, 67, 23]))  # [5, 12, 23, 34, 67] sorted list in ascending order   

def size(l):
    return len(l)
print(size([34, 12, 5, 67, 23])) 


