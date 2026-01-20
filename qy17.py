set={1,2,3,4,5}
set2={3,4,5,6,10,12}
#Add value in set1 
# set.add(12)
# output 
# print("add",set)
# 
# update 
# set.update(set2)
# print("updated set",set)
# 
# union
set.union(set2)
print("union",set)

#intersection
i=set.intersection(set2)
print("intersection print all common elements in both sets",i)

#difference elemts in set 1
set.difference(set2)
print("print difference elements only",set)

#difference elements in set 2
set2.difference(set)
print(set2)

#symmetric different print all common elemets in both sets 
print("print common elements ",set.symmetric_difference(set2))

#pop remove random value in set 
set.pop()
print("after pop",set)

#forzen for frezee element
fz=frozenset(set)
print(fz)
 
