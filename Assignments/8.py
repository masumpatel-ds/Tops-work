# Write a python program to check whether a list contains a sublist.

main_lst=[1,2,3,4,5]
sub_lst=[3,4]
if sub_lst[0] in main_lst and sub_lst[1] in main_lst:
    print("sublist is present")
else:
    print("sublist is not present")