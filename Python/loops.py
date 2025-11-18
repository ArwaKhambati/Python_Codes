for a in range(5): #for loop
    print("Iteration:", a)

i=0
while i<7:  #while loop
    print("Count:", i)
    i += 1   

def loop_function():
    l=[]
    for z in range(5):
        l.append(z)  #list creation using for loop
    #print("List:", l)
    return l
print(loop_function())


