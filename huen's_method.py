#To solve the initial value problem using the heun's method.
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
    y_predictor = y + h * f(x, y)
    y_corrector = y + (h / 2) * (f(x, y) + f(x + h, y_predictor))
    y = y_corrector
    x += h
    x_list.append(x)
    y_list.append(y)
    L.append([x, y])
print("The solutions at each step are:")
print(f"{pd.DataFrame(L, columns=['x', 'y'])}")
plt.plot(x_list, y_list, label="Solution by heun's Method",c='red')
plt.scatter(x_list, y_list, color='blue', label='Points')
plt.axhline(0,0,c="black")
plt.axvline(0,0,c="black")
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.legend()
plt.title("Heun's Method Solution")
plt.grid(True)
plt.show()