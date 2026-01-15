#To solve the initial value problem using the RK4 method.
import numpy as np, pandas as pd,matplotlib.pyplot as plt
ode = input("Enter  dy/dx in terma of x and y using pyton sysntax:");
def F(x,y,ode):
    return eval(ode)
def f(x,y):
    return F(x,y,ode)
x = float(input("Enter the initial value of x: "))
y = float(input("Enter the initial value of y: "))
h = float(input("Enter the step size: "))
n = int(input("Enter the number of steps: "))
L=[]
x_list=[]
y_list=[]
for i in range(n):
    k1 = h * f(x, y)
    k2 = h * f(x + h / 2, y + k1 / 2)
    k3 = h * f(x + h / 2, y + k2 / 2)
    k4 = h * f(x + h, y + k3)
    y += (k1 + 2 * k2 + 2 * k3 + k4) / 6
    x += h
    x_list.append(x)
    y_list.append(y)
    L.append([x, y])
print("The solutions at each step are:")
print(f"{pd.DataFrame(L, columns=['x', 'y'])}")
plt.plot(x_list, y_list, label='Solution by R-K-4 Method',c='red')
plt.scatter(x_list, y_list, color='blue', label='Points')
plt.axhline(0,0,c="black")
plt.axvline(0,0,c="black")
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.legend()
plt.title('RK4 Method Solution')
plt.grid(True)
plt.show()