# program to find Greatest common Divisor of two numbers. ex.the GCD of 20 and 28 is 4 and GCD of 98 and 56 is 14.


a=int(input("Enter First number"))
b=int(input("Enter second number"))
for i in range(1,a+1):
    if a%i==0 and b&i==0:
        gcd=i
print(gcd)