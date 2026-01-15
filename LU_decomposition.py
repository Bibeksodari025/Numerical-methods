#To solve system of linear equations by LU decomposition method.
import numpy as np, pandas as pd
import scipy.linalg as slg

n = int(input("Enter the no. of variables : "))
A = []
for i in range(n):
    A.append(list(map(float, input(f"Enter {i+1} row : ").split())))
A = np.array(A)
print("The matrix is :\n ",A)
B = np.array(list(map(float, input("Enter the constants terms: ").split())))
B = np.array(B)
print("The output matirx is :\n ",np.matrix(B))
P, L, U = slg.lu(A)
lum = slg.lu_factor(A)
print("The Lower triangular matrix is: \n", np.matrix(L))
print("The Upper triangular matrix is: \n", np.matrix(U))
print("The Permutation matrix is: \n", np.matrix(P))
x = slg.lu_solve(lum, B)
print(f"The solution is : {x}")


