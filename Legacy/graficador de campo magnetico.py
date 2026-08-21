import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk


# Función para calcular y graficar el campo magnético
def calcular_graficar():
    try:
        # Obtiene los valores de entrada del usuario
        I = float(entry_corriente.get())
        r_min = float(entry_r_min.get())
        r_max = float(entry_r_max.get())

        if r_min <= 0 or r_max <= 0 or r_max <= r_min:
            raise ValueError("Los valores de r deben ser positivos y r_max > r_min")

        # Constante k
        k = I / (2 * np.pi)

        # Genera los valores de r y calcula H
        r = np.linspace(r_min, r_max, 100)
        H = k / r

        # Muestra el valor de k y de H (mínimo y máximo) en la etiqueta de resultados
        resultado_texto.set(
            f"Resultados:\n"
            f"Constante k = {k:.4f} A·m\n"
            f"H_max = {H[0]:.4f} A/m (en r_min = {r_min} m)\n"
            f"H_min = {H[-1]:.4f} A/m (en r_max = {r_max} m)"
        )

        # Limpia el área de graficación antes de graficar
        ax1.clear()
        ax1.plot(r, H, label=f"H(r) = {k:.2f} / r", color='blue')
        ax1.set_title("Campo Magnético H en función de r")
        ax1.set_xlabel("Distancia r (m)")
        ax1.set_ylabel("Campo Magnético H (A/m)")
        ax1.grid(True)
        ax1.legend()

        # Dibuja la representación del conductor y el campo magnético
        canvas_conductor.delete("all")  # Limpia el canvas
        canvas_width, canvas_height = 500, 500  # Aumentamos el tamaño
        center_x, center_y = canvas_width // 2, canvas_height // 2
        radius_increment = int(400 * (r_max - r_min) / 6)  # Escala dinámica del radio

        # Dibuja el conductor
        canvas_conductor.create_oval(
            center_x - 15, center_y - 15, center_x + 15, center_y + 15, fill="black"
        )

        # Dibuja las líneas de campo magnético dinámicas
        num_lines = 6  # Número de líneas de campo
        for i in range(1, num_lines + 1):
            radius = i * radius_increment // num_lines
            canvas_conductor.create_oval(
                center_x - radius,
                center_y - radius,
                center_x + radius,
                center_y + radius,
                outline="blue",
            )

        # Actualiza la gráfica en el lienzo de Matplotlib
        canvas_graph.draw()

    except ValueError as e:
        tk.messagebox.showerror("Error", f"Entrada no válida: {e}")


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

ttk.Label(frame_input, text="Radio mínimo (r_min, m):").grid(row=1, column=0, sticky=tk.W, pady=5)
entry_r_min = ttk.Entry(frame_input)
entry_r_min.grid(row=1, column=1, pady=5)

ttk.Label(frame_input, text="Radio máximo (r_max, m):").grid(row=2, column=0, sticky=tk.W, pady=5)
entry_r_max = ttk.Entry(frame_input)
entry_r_max.grid(row=2, column=1, pady=5)

# Botón para calcular y graficar
btn_calcular = ttk.Button(frame_input, text="Calcular y Graficar", command=calcular_graficar)
btn_calcular.grid(row=3, column=0, columnspan=2, pady=10)

# Etiqueta para mostrar el resultado de k y H
resultado_texto = tk.StringVar()
resultado_label = ttk.Label(frame_input, textvariable=resultado_texto, foreground="green")
resultado_label.grid(row=4, column=0, columnspan=2, pady=10)

# Lienzo para las gráficas
frame_graph = ttk.Frame(root, padding="10")
frame_graph.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

fig, ax1 = plt.subplots(figsize=(5, 4))
canvas_graph = FigureCanvasTkAgg(fig, master=frame_graph)
canvas_graph.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# Lienzo para representar el conductor y el campo
canvas_conductor = tk.Canvas(frame_graph, width=500, height=500, bg="white")  # Tamaño incrementado
canvas_conductor.pack(side=tk.BOTTOM, pady=10)

# Inicia la aplicación
root.mainloop()
