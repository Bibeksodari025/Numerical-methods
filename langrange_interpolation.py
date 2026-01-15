# To find lagrange interpolation polynomial for the given data.
import numpy as np, sympy as sp, matplotlib.pyplot as plt
n = int(input("Enter the no. of data points : "))
X = np.array(list(map(float, input("Enter the all x-data : ").split())))
Y = np.array(list(map(float, input("Enter the all y-data : ").split())))
Xp = float(input("Enter the point to interpolate : "))
x = sp.symbols('x')
poly = 0
for i in range(n):
    lf = 1
    for j in range(n):
        if i != j:
            lf *= (x - X[j]) / (X[i] - X[j])
    poly += Y[i] * lf
poly = sp.simplify(poly)
print(f"The Lagrange interpolation polynomial is : {poly}")
int_val = poly.subs(x, Xp)
print(f"The interpolated value at x = {Xp} is : {int_val}")
# drawing the graph
f = sp.lambdify(x, poly, 'numpy')
x_vals = np.linspace(min(X)-2, max(X) + 2, 1000)
plt.plot(x_vals,f(x_vals),c='red', label='Lagrange Polynomial')
plt.axhline(0,0,c="black")
plt.axvline(0,0,c="black")
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.scatter(Xp,f(Xp), color='blue',label='Interpolated Point')
plt.text(Xp,f(Xp), f'({Xp}, {f(Xp)})')
plt.legend()
plt.grid(True)
plt.show()


