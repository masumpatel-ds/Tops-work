# Counting the frequecies in a list using a dictionary in python.
# input:[1,1,1,5,5,3,1,3,3,1,4,4,4,2,2,2,2]
# output:1:5,2:4,3:3,4:3,5:2

list=[1,2,3,4,2,3,4,5,6,8,6,8,9,5,6,7,7,3,2]
dict={}
for i in list:
    dict[i]=list.count(i)
print(dict)