# Write a python program to add 'int' at the end of a given string(lenght should be at least 3).
# if the given string already ends with 'ing' then add 'ly' instead if the string lenght of the given
# string is less than 3, leave it unchanged. 

string=input("Enter name")
if len(string)>=3:
    if string.endswith("ing"):
        s=string+"ly"
    else:
        s=string+"ing"
print("result",s)