#To solve the system of linear equations using Gauss-seidal method.
import numpy as np, pandas as pd
n = int(input("Enter the number of variables: "))
print("Enter augmented matrix:")

A=[]
for i in range(n):
    A.append(list(map(float,input(f"Enter the {i+1}th row:").split())))
A = np.array(A)
print("The augumented matrix is :\n ",A)

x = list(map(float,input(f"Enter the initial vector:").split()))
x = np.array(x)
print("The initial guess is :\n ",x)
e,N = float(input("Enter the tolorence error: ")),int(input("Enter the max no. of iterations: "))
itr =1
T=[]
while itr<=N:
    x_old = np.copy(x)
    for i in range(n):
        S = 0
        for j in range(n):
            if i != j:
                S += A[i,j] * x[j]
        x[i] = (A[i, -1] - S) / A[i, i]
    T.append([itr] + [x[i] for i in range(n)])

    err = np.abs(x_old - x)
    if( np.all(err < e)):
        print(pd.DataFrame(T, columns=['Iteration'] + [f'x{i+1}' for i in range(n)]).to_string(index=False))
        break
    itr += 1
if itr> N:
    print(f"Root does not converge in {N} iterations.")
else:
    print(f'The solution is {x} in {itr} iterations.')



