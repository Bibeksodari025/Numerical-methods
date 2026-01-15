import numpy as np
import pandas as pd

# Input
n = int(input("Enter the number of variables: "))
print("Enter augmented matrix (coefficients + constant term):")
A = []
for i in range(n):
    A.append(list(map(float, input(f"Enter the {i+1}th row: ").split())))
A = np.array(A)

print("\nThe augmented matrix is:\n", A)

# Initial guess
x = list(map(float, input("Enter the initial vector: ").split()))
if len(x) != n:
    raise ValueError("Initial guess must have the same number of elements as variables.")
x = np.array(x, dtype=float)

print("The initial guess is:\n", x)

# Error tolerance and iteration count
e = float(input("Enter the tolerance error: "))
N = int(input("Enter the max number of iterations: "))

itr = 1
T = []

# Iterative process
while itr <= N:
    x_old = np.copy(x)
    
    for i in range(n):
        S = 0
        for j in range(n):
            if j != i:
                S += A[i, j] * x[j]
        x[i] = (A[i, -1] - S) / A[i, i]

    # Record the iteration after full update
    T.append([itr] + list(np.round(x, 6)))

    # Check for convergence
    err = np.abs(x - x_old)
    if np.all(err < e):
        break
    
    itr += 1

# Output
df = pd.DataFrame(T, columns=['Iteration'] + [f'x{i+1}' for i in range(n)])
print("\nIterations:")
print(df.to_string(index=False))

if itr > N:
    print(f"\n❌ Root does not converge in {N} iterations.")
else:
    print(f"\n✅ The solution is:")
    for i in range(n):
        print(f"x{i+1} = {x[i]:.6f} in {itr} iterations.")
