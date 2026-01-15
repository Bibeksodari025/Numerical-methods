#To find the least eigenvalue and corresponding eigenvector of a square matrix by inverse power method.
import numpy as np, pandas as pd
def inv(A):
    try:
        return np.linalg.inv(A)
    except:
        print("Matrix is singular, cannot compute inverse.")

n = int(input("Enter the order of square matrix: "))
B = []
for i in range(n):
    B.append(list(map(float, input(f"Enter {i+1} row : ").split())))
B = np.array(B)

A = np.array(inv(B))
print("The inverse square matrix is: \n", np.matrix(A))
x = np.array(list(map(float, input("Enter the initial vector: ").split())))
e,N = float(input("Enter the tolerance error: ")), int(input("Enter the maximum number of iterations: "))
itr = 1
oldev = 0
T = []
while itr<=N:
    y = np.dot(A, x)
    maxev = np.max(np.abs(y))
    for i in range(n):
        x[i] = y[i] / maxev
    error = np.abs(maxev - oldev)
    T.append([itr, maxev,y])    
    oldev = maxev
    if error < e:
        print((pd.DataFrame(T, columns=['Iteration', 'Eigenvalue','EigenVector']).to_string(index=False)))
        break
    itr += 1
if( itr > N):
    print(f"No least eigenvalue found in {N} iterations.")
else:
    print(f"The least eigenvalue is: {1/oldev} in {itr} iterations.")


