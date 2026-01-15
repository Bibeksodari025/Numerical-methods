import pandas as pd,numpy as np
import matplotlib.pyplot as plt
eqn = input("Enter the expression in the python syntax: ")
def F(x,eqn):
    return eval(eqn)
def f(x):
    return F(x,eqn)
def g(f,x,h=1e-10):
    return (f(x+h) - f(x-h)) / (2*h)
a = float(input("Enter the initial guess: "))
e,N = float(input("Enter the tolorence error: ")),float(input("Enter the max no. of iterations: "))
itr =1
A = []
m = []
while itr<=N and g(f,a)!=0:
    c = a - f(a) / g(f, a)
    A.append([itr, a, f(a), g(f, a), c, f(c)])
    m.append(c)
    error = abs(f(c))
    a = c
    if error < e:
        print(pd.DataFrame(A,columns=['itr', 'a', 'f(a)', 'g(f,a)', 'c', 'f(c)']).to_string(index=False))
        print(f"The approx. root is {c:.06} in {itr} iterations.")
        break
    itr += 1
else:
    if(g(f,a) == 0):
        print("The derivative is zero, try another choice...")
    
if(itr>N):
    print(f"Root does not converge in {N} iterations.")
else:
    x = np.linspace(-6, 7, 1000)
    plt.plot(x, f(x), color='red', label=eqn)
    plt.axhline(0, 0, color="black")
    plt.axvline(0, 0, color="black")
    plt.xlabel('x')
    plt.ylabel('f(X)')
    plt.legend()
    plt.grid(True)
    plt.title("Newton-Raphson method")
    m = np.array(m)
    plt.scatter(m,f(m))
    for i,val in enumerate(m):
        plt.text(val, f(val), f'{i+1}')
    plt.show()



