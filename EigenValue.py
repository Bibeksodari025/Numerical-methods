#To find the dominant eigenvalue and corresponding eigenvector of a square matrix by power method.
import numpy as np, pandas as pd
n = int(input("Enter the order of square matrix: "))
A = []
for i in range(n):
    A.append(list(map(float, input(f"Enter {i+1} row : ").split())))
A = np.array(A)
print("The square matrix is: \n", np.matrix(A))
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
    print(f"No dominant eigenvalue found in {N} iterations.")
else:
    print(f"The dominant eigenvalue is: {oldev} in {itr} iterations.")
    print("The corresponding eigenvector is: \n", np.matrix(y))


