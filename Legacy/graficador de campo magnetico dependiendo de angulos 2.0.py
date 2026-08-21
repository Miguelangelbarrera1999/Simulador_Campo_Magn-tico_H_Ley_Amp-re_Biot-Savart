import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# Función para calcular y graficar el campo magnético
def calcular_graficar():
    try:
        # Obtiene los valores de entrada del usuario
        I = float(entry_corriente.get())
        R = float(entry_radio.get())
        
        if R <= 0:
            raise ValueError("El radio debe ser positivo")

        # Constante k
        k = I / (2 * np.pi * R)

        # Genera los valores de theta y calcula H
        theta = np.linspace(0, 2 * np.pi, 100)
        H = k / theta

        # Limpia el área de graficación antes de graficar
        ax1.clear()
        ax1.plot(theta, H, label=f"H(\u03b8) = {k:.2f} / \u03b8", color='blue')
        ax1.set_title("Campo Magnético H en función de \u03b8")
        ax1.set_xlabel("Ángulo \u03b8 (radianes)")
        ax1.set_ylabel("Campo Magnético H (A/m)")
        ax1.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
        ax1.set_xticklabels(['0', '$\pi/2$', '$\pi$', '$3\pi/2$', '$2\pi$'])
        ax1.grid(True)
        ax1.legend()

        # Actualiza la gráfica en el lienzo de Matplotlib
        canvas_graph.draw()

        # Calcula H para un ángulo específico si se ingresó
        try:
            theta_specific = float(entry_theta.get())
            if theta_specific <= 0:
                raise ValueError("\u03b8 debe ser positivo")
            H_specific = k / theta_specific
            result_label.config(text=(
                f"Constante k: {k:.2f}\n"
                f"H(\u03b8={theta_specific} rad): {H_specific:.2f} A/m\n"
                f"H máximo: {np.max(H):.2f} A/m\n"
                f"H mínimo: {np.min(H):.2f} A/m"
            ))
        except ValueError:
            result_label.config(text=(
                f"Constante k: {k:.2f}\n"
                f"H máximo: {np.max(H):.2f} A/m\n"
                f"H mínimo: {np.min(H):.2f} A/m"
            ))

    except ValueError as e:
        messagebox.showerror("Error", f"Entrada no válida: {e}")

# Configuración principal de la ventana
root = tk.Tk()
root.title("Simulación del Campo Magnético")
root.geometry("900x700")

# Estilo elegante usando ttk
style = ttk.Style()
style.theme_use("clam")

# Marco para la entrada de datos
frame_input = ttk.Frame(root, padding="10")
frame_input.pack(side=tk.LEFT, fill=tk.Y)

# Etiquetas y campos de entrada
ttk.Label(frame_input, text="Corriente (I, A):").grid(row=0, column=0, sticky=tk.W, pady=5)
entry_corriente = ttk.Entry(frame_input)
entry_corriente.grid(row=0, column=1, pady=5)

ttk.Label(frame_input, text="Radio (R, m):").grid(row=1, column=0, sticky=tk.W, pady=5)
entry_radio = ttk.Entry(frame_input)
entry_radio.grid(row=1, column=1, pady=5)

ttk.Label(frame_input, text="Ángulo específico (\u03b8, rad):").grid(row=2, column=0, sticky=tk.W, pady=5)
entry_theta = ttk.Entry(frame_input)
entry_theta.grid(row=2, column=1, pady=5)

# Botón para calcular y graficar
btn_calcular = ttk.Button(frame_input, text="Calcular y Graficar", command=calcular_graficar)
btn_calcular.grid(row=3, column=0, columnspan=2, pady=10)

# Lienzo para las gráficas
frame_graph = ttk.Frame(root, padding="10")
frame_graph.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

fig, ax1 = plt.subplots(figsize=(7, 5))
canvas_graph = FigureCanvasTkAgg(fig, master=frame_graph)
canvas_graph.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# Etiqueta para mostrar resultados
result_label = ttk.Label(frame_input, text="", anchor="w", justify="left")
result_label.grid(row=4, column=0, columnspan=2, pady=10)

# Inicia la aplicación
root.mainloop()
