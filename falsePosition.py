import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
equ= input("Enter the expression in the python syntax:")
def F(x,equ): 
    return eval(equ)
def f(x):
    return F(x,equ)
a,b = float(input("Enter the first guess: ")), float(input("Enter the second guess: "))

if(f(a)*f(b)>0):
    print(f"No root lies between {a} and {b}")
else:
    e,N = float(input("Enter the tolorence error: ")), float(input("Enter the max no. of iterations: "))
itr = 1
A = []
m=[]
while itr <= N:
    c = (a*f(b)-b*f(a))/(f(b)-f(a))
    A.append([itr,a,b,f(a),f(b),c,f(c)])
    m.append(c)
    if(f(c)*f(a)<0):
        b = c
    else:
        a = c
    error = abs(b-a)
    if(error<e):
        A = pd.DataFrame(A,columns=['itr','a','b','f(a)','f(b)','c','f(c)'])
        print(A.to_string(index=False))
        print(f"The approx. root is {c:.06} in {itr} iterations.")
        break
    itr = itr + 1
if(itr > N):
    print(f"Solution doesnot converges in {N} iterations.")
m = np.array(m)
x = np.linspace(-5,5,1000)
plt.plot(x,f(x),color='red',label=equ)
plt.axhline(0,0,color="black")
plt.axvline(0,0,color="black")
plt.xlabel('x')
plt.ylabel('f(X)')
plt.legend()
plt.grid(True)
plt.title("False position method")
plt.scatter(m,f(m))
for i,val in enumerate(m):
    plt.text(val,f(val),f'{i+1}')
plt.show()
