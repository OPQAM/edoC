
#Bubble Sort -only works locally

mylist = [2, 3, 1]
oldvalue = mylist[0]
i = 0

for element in mylist:
    if element < oldvalue:
        newvalue = element
        mylist[i-1] = newvalue
        mylist[i] = oldvalue
        i += 1
    else:
        try:
            oldvalue = mylist[i]
        except IndexError:
            print("Bof")
        i += 1
        

print(mylist)