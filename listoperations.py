a1=[1,2,3]
a2=[4,5,6]
print(a1 + a2)
print(a1 *3)

# append adds a number to the end of the list
a2.append(4)
print(a2)

# insert,. inserts a number intoa given index
a1.insert(2,89)
print(a1)

#extend adds a list to another list
a2.extend(a1)
print(a2)
a1.extend([6])
print(a2)