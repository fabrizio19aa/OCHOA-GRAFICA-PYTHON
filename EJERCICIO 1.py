import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

t = sp.symbols('t')

x = sp.exp(-t/3)*sp.cos(2*sp.pi*t + sp.pi/4)

v = sp.diff(x,t)
a = sp.diff(v,t)

x_fun = sp.lambdify(t,x,'numpy')
v_fun = sp.lambdify(t,v,'numpy')
a_fun = sp.lambdify(t,a,'numpy')

T = np.linspace(0,6,1000)

plt.figure(figsize=(8,5))
plt.plot(T,x_fun(T))
plt.title("Posición x(t)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Posición (m)")
plt.grid()
plt.show()

plt.figure(figsize=(8,5))
plt.plot(T,v_fun(T))
plt.title("Velocidad v(t)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Velocidad (m/s)")
plt.grid()
plt.show()

plt.figure(figsize=(8,5))
plt.plot(T,a_fun(T))
plt.title("Aceleración a(t)")
plt.xlabel("Tiempo (s)")
plt.ylabel("Aceleración (m/s²)")
plt.grid()
plt.show()