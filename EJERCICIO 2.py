import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

# Variable
t = sp.symbols('t')

# Función
x = sp.exp(-t/3) * sp.cos(2*sp.pi*t + sp.pi/4)

# Derivadas
v = sp.diff(x, t)
a = sp.diff(v, t)

print("Posición:")
sp.pprint(x)

print("\nVelocidad:")
sp.pprint(v)

print("\nAceleración:")
sp.pprint(a)

# Convertir a funciones numéricas
x_fun = sp.lambdify(t, x, 'numpy')
v_fun = sp.lambdify(t, v, 'numpy')
a_fun = sp.lambdify(t, a, 'numpy')

# Tiempo
T = np.linspace(0, 6, 1000)

# Evaluar
x_val = x_fun(T)
v_val = v_fun(T)
a_val = a_fun(T)

# Subplots
fig, ax = plt.subplots(3, 1, figsize=(10,8))

ax[0].plot(T, x_val, color='red')
ax[0].set_title('Posición x(t)')
ax[0].grid()

ax[1].plot(T, v_val, color='blue')
ax[1].set_title('Velocidad v(t)')
ax[1].grid()

ax[2].plot(T, a_val)
ax[2].set_title('Aceleración a(t)')
ax[2].grid()

plt.tight_layout()
plt.show()