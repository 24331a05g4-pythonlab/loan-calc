import math
P=float(input('Enter the loan amount:'))
x=float(input('Enter the annual interest rate in %:'))
r=x/100/12
print("Then the montly interest rate will be ",r)
y=int(input('Loan term in years:'))
n=y*12
print('Number of months:',n)
q=math.pow(1+r,n)
M=P*((r*q)/(q-1))
print("Finally monthly payment will be ",M)