# Write a python program to find the hightest 3 values in a dictionary.

scores={'a':50,'b':75,'c':30,'d':60}
values=scores.values()
sorted_values=sorted(values,reverse=True)
result=sorted_values[:3]
print("Top 3 values",result)