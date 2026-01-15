import pandas as pd,numpy as np
import matplotlib.pyplot as plt
eqn = input("Enter the expression in the python syntax: ")
def F(x,eqn):
    return eval(eqn)
def f(x):
    return F(x,eqn)
a,b = float(input("Enter the first guess: ")),float(input("Enter the second guess: "))
e,N = float(input("Enter the tolorence error: ")),float(input("Enter the max no. of iterations: "))
itr = 1
A = []
m=[]
while itr<=N and (f(a)!=f(b)):
    c = (a*f(b) - b*f(a))/(f(b)-f(a))
    A.append([itr, a, b, f(a), f(b), c, f(c)])
    m.append(c)
    a = b
    b = c
    error = abs(f(c))
    if error < e:
        print(pd.DataFrame(A, columns=['itr', 'a', 'b', 'f(a)', 'f(b)', 'c', 'f(c)']).to_string(index=False))
        print(f"The approx. root is {c} in {itr} iterations.")
        break
    itr += 1
else:
    if(f(a) == f(b)):
        print("The function is not converging, try another choice")
if itr > N:
    print(f"Root doesnot converges in {N} iterations.")
else:
    x = np.linspace(-6, 7, 1000)
    plt.plot(x, f(x), color='red', label=eqn)
    plt.axhline(0, 0, color="black")
    plt.axvline(0, 0, color="black")
    plt.xlabel('x')
    plt.ylabel('f(X)')
    plt.legend()
    plt.grid(True)
    plt.title("Secant method")
    m = np.array(m)
    plt.scatter(m,f(m))
    for i,val in enumerate(m):
        plt.text(val, f(val), f'{i+1}')
    plt.show()
