# Write a python program to unzip a list of tuples into a dictionary

lst_com=[('Ahmedabad','Kankariya'),('Mumbai','juhu'),('Kolkata','Bridge')]
lstCity,lstPlace=zip(*lst_com)
print(lstCity)
print(lstPlace)