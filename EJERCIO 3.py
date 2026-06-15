import numpy as np
import matplotlib.pyplot as plt
import sympy as sp
from scipy.integrate import simpson
from matplotlib.widgets import Slider

# Variable
t = sp.symbols('t')

# Función
x = sp.exp(-t/3) * sp.cos(2*sp.pi*t + sp.pi/4)

# Derivadas
v = sp.diff(x, t)
a = sp.diff(v, t)

# Funciones numéricas
v_fun = sp.lambdify(t, v, 'numpy')
a_fun = sp.lambdify(t, a, 'numpy')

# Tiempo
T = np.linspace(0, 6, 1000)

v_val = v_fun(T)
a_val = a_fun(T)

# Figura
fig, ax = plt.subplots(figsize=(10,5))
plt.subplots_adjust(bottom=0.25)

ax.plot(T, v_val, label='v(t)')
ax.plot(T, a_val, label='a(t)')
ax.legend()
ax.grid()

# Slider
ax_slider = plt.axes([0.2, 0.1, 0.6, 0.03])

slider = Slider(
    ax_slider,
    't',
    0.1,
    6.0,
    valinit=6.0,
    valstep=0.1
)

texto = fig.text(0.05, 0.02, "", fontsize=10)

def actualizar(valor):

    tmax = slider.val

    mask = T <= tmax

    t_aux = T[mask]
    v_aux = v_val[mask]
    a_aux = a_val[mask]

    int_v_trap = np.trapz(v_aux, t_aux)
    int_a_trap = np.trapz(a_aux, t_aux)

    int_v_simp = simpson(v_aux, x=t_aux)
    int_a_simp = simpson(a_aux, x=t_aux)

    texto.set_text(
        f"Integral v(t): Trapz={int_v_trap:.4f}  Simpson={int_v_simp:.4f}\n"
        f"Integral a(t): Trapz={int_a_trap:.4f}  Simpson={int_a_simp:.4f}"
    )

    fig.canvas.draw_idle()

slider.on_changed(actualizar)
actualizar(6)

plt.show()