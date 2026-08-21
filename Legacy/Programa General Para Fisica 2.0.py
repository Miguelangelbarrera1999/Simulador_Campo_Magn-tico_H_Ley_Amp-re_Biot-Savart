import math
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import matplotlib.pyplot as plt
import numpy as np




#PROGRAMA 1

def calcular_p1_gui(a_mm):
    # Convertir a a metros
    a = a_mm / 1000  # mm a metros

    # Definir corrientes
    I1, I2, I3 = 1, 2, 3  # en amperios

    # Calcular distancias (r)
    r1 = r2 = r3 = math.sqrt((a / 2)**2 + (a / 2)**2)  # Diagonal desde los vértices al centro
    # r2 = a / 2  # Distancia directa en el eje x

    # Calcular magnitudes de H usando la fórmula H = I / (2 * pi * r)
    H1 = I1 / (2 * math.pi * r1)
    H2 = I2 / (2 * math.pi * r2)
    H3 = I3 / (2 * math.pi * r3)

    # Definir ángulos de cada campo respecto al eje x (en grados)
    theta1 = 315  # H1 apunta hacia abajo a la derecha
    theta2 = 45    # H2 apunta hacia la derecha
    theta3 = 135  # H3 apunta hacia arriba a la izquierda

    # Convertir ángulos a radianes para cálculo de componentes
    theta1_rad = math.radians(theta1)
    theta2_rad = math.radians(theta2)
    theta3_rad = math.radians(theta3)

    # Calcular componentes de los campos
    H1x = H1 * math.cos(theta1_rad)
    H1y = H1 * math.sin(theta1_rad)

    H2x = H2 * math.cos(theta2_rad)
    H2y = H2 * math.sin(theta2_rad)

    H3x = H3 * math.cos(theta3_rad)
    H3y = H3 * math.sin(theta3_rad)

    # Calcular componentes resultantes
    Hpx = H1x + H2x + H3x
    Hpy = H1y + H2y + H3y

    # Calcular magnitud y ángulo del campo resultante
    Hp = math.sqrt(Hpx**2 + Hpy**2)
    theta_p = math.degrees(math.atan2(Hpy, Hpx))

    # Mostrar resultados
    resultados = {
        "Distancias (r en metros)": {"r1": r1, "r2": r2, "r3": r3},
        "Angulos (°)": {"theta1": theta1, "theta2": theta2, "theta3": theta3},
        "Magnitudes (H en A/m)": {"H1": H1, "H2": H2, "H3": H3},
        "Componentes (H en A/m)": {"H1x": H1x, "H1y": H1y, "H2x": H2x, "H2y": H2y, "H3x": H3x, "H3y": H3y},
        "Resultante (H en A/m)": {"Hpx": Hpx, "Hpy": Hpy, "Hp": Hp},
        "Angulo resultante (°)": {"theta_p": theta_p}
    }

    return resultados

def calcular_p2_gui(a_mm):
    # Convertir a a metros
    a = a_mm / 1000  # mm a metros

    # Definir corrientes
    I1, I2, I3 = 1, 2, 3  # en amperios

    # Calcular distancias (r)
    r1 = r2 = math.sqrt((a / 2)**2 + a**2)  # H1 hacia P2 H2 hacia P2
    r3 = a  # H3 directamente abajo

    # Calcular magnitudes de H usando la fórmula H = I / (2 * pi * r)
    H1 = I1 / (2 * math.pi * r1)
    H2 = I2 / (2 * math.pi * r2)
    H3 = I3 / (2 * math.pi * r3)

    # Definir ángulos de cada campo respecto al eje x (en grados)
    theta1 = 296.57  # H1 hacia abajo a la izquierda
    theta2 = 63.43   # H2 hacia abajo a la derecha
    theta3 = 90  # H3 directamente abajo

    # Convertir ángulos a radianes para cálculo de componentes
    theta1_rad = math.radians(theta1)
    theta2_rad = math.radians(theta2)
    theta3_rad = math.radians(theta3)

    # Calcular componentes de los campos
    H1x = H1 * math.cos(theta1_rad)
    H1y = H1 * math.sin(theta1_rad)

    H2x = H2 * math.cos(theta2_rad)
    H2y = H2 * math.sin(theta2_rad)

    H3x = H3 * math.cos(theta3_rad)
    H3y = H3 * math.sin(theta3_rad)

    # Calcular componentes resultantes
    Hpx = H1x + H2x + H3x
    Hpy = H1y + H2y + H3y

    # Calcular magnitud y ángulo del campo resultante
    Hp = math.sqrt(Hpx**2 + Hpy**2)
    theta_p = math.degrees(math.atan2(Hpy, Hpx))

    # Mostrar resultados
    resultados = {
        "Distancias (r en metros)": {"r1": r1, "r2": r2, "r3": r3},
        "Angulos (°)": {"theta1": theta1, "theta2": theta2, "theta3": theta3},
        "Magnitudes (H en A/m)": {"H1": H1, "H2": H2, "H3": H3},
        "Componentes (H en A/m)": {"H1x": H1x, "H1y": H1y, "H2x": H2x, "H2y": H2y, "H3x": H3x, "H3y": H3y},
        "Resultante (H en A/m)": {"Hpx": Hpx, "Hpy": Hpy, "Hp": Hp},
        "Angulo resultante (°)": {"theta_p": theta_p}
    }

    return resultados

def calcular_p3_gui(a_mm):
    # Convertir a a metros
    a = a_mm / 1000  # mm a metros

    # Definir corrientes
    I1, I2, I3 = 1, 2, 3  # en amperios

    # Calcular distancias (r)
    r1 = r3 = a  # H1 directamente a la derecha H3 hacia arriba
    r2 = math.sqrt(a**2 + a**2)  # H2 de manera tangencial

    # Calcular magnitudes de H usando la fórmula H = I / (2 * pi * r)
    H1 = I1 / (2 * math.pi * r1)
    H2 = I2 / (2 * math.pi * r2)
    H3 = I3 / (2 * math.pi * r3)

    # Definir ángulos de cada campo respecto al eje x (en grados)
    theta1 = 0  # H1 directamente a la derecha
    theta2 = 45  # H2 hacia arriba a la derecha
    theta3 = 90  # H3 directamente hacia arriba

    # Convertir ángulos a radianes para cálculo de componentes
    theta1_rad = math.radians(theta1)
    theta2_rad = math.radians(theta2)
    theta3_rad = math.radians(theta3)

    # Calcular componentes de los campos
    H1x = H1 * math.cos(theta1_rad)
    H1y = H1 * math.sin(theta1_rad)

    H2x = H2 * math.cos(theta2_rad)
    H2y = H2 * math.sin(theta2_rad)

    H3x = H3 * math.cos(theta3_rad)
    H3y = H3 * math.sin(theta3_rad)

    # Calcular componentes resultantes
    Hpx = H1x + H2x + H3x
    Hpy = H1y + H2y + H3y

    # Calcular magnitud y ángulo del campo resultante
    Hp = math.sqrt(Hpx**2 + Hpy**2)
    theta_p = math.degrees(math.atan2(Hpy, Hpx))

    # Mostrar resultados
    resultados = {
        "Distancias (r en metros)": {"r1": r1, "r2": r2, "r3": r3},
        "Angulos (°)": {"theta1": theta1, "theta2": theta2, "theta3": theta3},
        "Magnitudes (H en A/m)": {"H1": H1, "H2": H2, "H3": H3},
        "Componentes (H en A/m)": {"H1x": H1x, "H1y": H1y, "H2x": H2x, "H2y": H2y, "H3x": H3x, "H3y": H3y},
        "Resultante (H en A/m)": {"Hpx": Hpx, "Hpy": Hpy, "Hp": Hp},
        "Angulo resultante (°)": {"theta_p": theta_p}
    }

    return resultados


# Nueva función para graficar
def graficar(a_mm, punto):
    a = a_mm / 1000  # Convertir de mm a metros
    fig, ax = plt.subplots()

    # Coordenadas de los conductores y puntos
    conductores = {"C1": (a, a), "C2": (-a, a), "C3": (-a, -a)}
    puntos = {"P1": (0, 0), "P2": (0, -a), "P3": (a, -a)}
    
    # Posición del punto seleccionado
    x_p, y_p = puntos[punto]

    # Dibujar conductores
    for conductor, (x, y) in conductores.items():
        ax.plot(x, y, 'ro', label=conductor)
        ax.text(x, y, conductor, fontsize=10, ha="center")

    # Dibujar punto seleccionado
    ax.plot(x_p, y_p, 'bo', label=f"{punto}")
    ax.text(x_p, y_p, punto, fontsize=12, color="blue", ha="center")

    # Dibujar vectores de campo magnético
    if punto == "P1":
        resultados = calcular_p1_gui(a_mm)
    elif punto == "P2":
        resultados = calcular_p2_gui(a_mm)
    elif punto == "P3":
        resultados = calcular_p3_gui(a_mm)

    # Dibujar vectores para cada conductor
    colores = ["green", "orange", "purple"]
    for i, (Hx, Hy) in enumerate(zip(
            [resultados["Componentes (H en A/m)"]["H1x"], resultados["Componentes (H en A/m)"]["H2x"], resultados["Componentes (H en A/m)"]["H3x"]],
            [resultados["Componentes (H en A/m)"]["H1y"], resultados["Componentes (H en A/m)"]["H2y"], resultados["Componentes (H en A/m)"]["H3y"]]
        )):
        ax.quiver(x_p, y_p, Hx, Hy, angles="xy", scale_units="xy", scale=1, color=colores[i], label=f"H{i+1}")

    # Dibujar vector resultante
    Hpx, Hpy = resultados["Resultante (H en A/m)"]["Hpx"], resultados["Resultante (H en A/m)"]["Hpy"]
    ax.quiver(x_p, y_p, Hpx, Hpy, angles="xy", scale_units="xy", scale=1, color="red", label="H_resultante")

    # Configurar el gráfico
    ax.set_xlim(-2 * a, 2 * a)
    ax.set_ylim(-2 * a, 2 * a)
    ax.axhline(0, color='black', linewidth=0.5)
    ax.axvline(0, color='black', linewidth=0.5)
    ax.grid(True, linestyle='--', alpha=0.7)
    ax.legend()
    ax.set_title("Visualización de Campo Magnético")
    ax.set_xlabel("X (m)")
    ax.set_ylabel("Y (m)")


# Mostrar el gráfico en una ventana interactiva
    plt.tight_layout()
    plt.show()

    return fig


# Modificación en la función `calcular` para incluir el gráfico
def calcular():
    try:
        a_mm = float(entry_a.get())
        punto = seleccion_punto.get()

        if punto not in ["P1", "P2", "P3"]:
            raise ValueError("Seleccione un punto válido.")

        # Mostrar resultados en texto
        if punto == "P1":
            resultados = calcular_p1_gui(a_mm)
        elif punto == "P2":
            resultados = calcular_p2_gui(a_mm)
        elif punto == "P3":
            resultados = calcular_p3_gui(a_mm)

        text_resultados.delete(1.0, tk.END)
        for clave, valores in resultados.items():
            text_resultados.insert(tk.END, f"{clave}:\n")
            for subclave, valor in valores.items():
                text_resultados.insert(tk.END, f"  {subclave}: {valor:.6f}\n")
            text_resultados.insert(tk.END, "\n")

        # Generar gráfico
        fig = graficar(a_mm, punto)

        # Mostrar gráfico en la interfaz
        global canvas  # Necesario para evitar que el gráfico desaparezca
        if canvas:
            canvas.get_tk_widget().destroy()
        canvas = FigureCanvasTkAgg(fig, master=frame_grafico)
        canvas.draw()
        canvas.get_tk_widget().pack()

    except ValueError as e:
        messagebox.showerror("Error", f"Error en la entrada: {e}")




#PROGRAMA 2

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





# PROGRAMA 3

# Función para calcular y graficar el campo magnético
def calcular_graficar3():
    try:
        # Obtiene los valores de entrada del usuario
        I = float(entry_corriente3.get())
        R = float(entry_radio3.get())

        if R <= 0:
            raise ValueError("El radio (R) debe ser mayor a 0.")

        # Constante k
        k = I / R

        # Genera los valores de theta y calcula H
        # linspace genera valores dentro de un rango para poder realizar la respectiva grafica
        theta = np.linspace(0.1, 2 * np.pi, 100)  # Evita división por cero en theta
        H = k / theta

        # Limpia el área de graficación antes de graficar
        ax3.clear()
        ax3.plot(theta, H, label=f"H(\u03b8) = {k:.2f} / \u03b8", color='blue')
        ax3.set_title("Campo Magnético H en función de \u03b8")
        ax3.set_xlabel("Ángulo \u03b8 (radianes)")
        ax3.set_ylabel("Campo Magnético H (A/m)")
        ax3.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
        ax3.set_xticklabels(['0', '$\pi/2$', '$\pi$', '$3\pi/2$', '$2\pi$'])
        ax3.grid(True)
        ax3.legend()

        # Actualiza la gráfica en el lienzo de Matplotlib
        canvas_graph3.draw()

        # Muestra los resultados en el apartado de resultados
        result_text3.set(f"Constante k: {k:.2f}\nCampo H máximo: {np.max(H):.2f} A/m\nCampo H mínimo: {np.min(H):.2f} A/m")

    except ValueError as e:
        tk.messagebox.showerror("Error", f"Entrada no válida: {e}")




# PROGRAMA 4

# Función para calcular y graficar el campo magnético
def calcular_graficar4():
    try:
        # Obtiene los valores de entrada del usuario
        I = float(entry_corriente4.get())
        R = float(entry_radio4.get())
        
        if R <= 0:
            raise ValueError("El radio debe ser positivo")

        # Constante k (mismo cálculo que en el programa 3)
        k = I / R

        # Genera los valores de theta y calcula H
        theta = np.linspace(0.1, 2 * np.pi, 100)  # Evita división por cero en theta
        H = k / theta

        # Limpia el área de graficación antes de graficar
        ax4.clear()
        ax4.plot(theta, H, label=f"H(\u03b8) = {k:.2f} / \u03b8", color='blue')
        ax4.set_title("Campo Magnético H en función de \u03b8")
        ax4.set_xlabel("Ángulo \u03b8 (radianes)")
        ax4.set_ylabel("Campo Magnético H (A/m)")
        ax4.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
        ax4.set_xticklabels(['0', '$\pi/2$', '$\pi$', '$3\pi/2$', '$2\pi$'])
        ax4.grid(True)
        ax4.legend()

        # Actualiza la gráfica en el lienzo de Matplotlib
        canvas_graph4.draw()

        # Calcula H para un ángulo específico si se ingresó
        try:
            theta_specific = float(entry_theta4.get())
            if theta_specific <= 0:
                raise ValueError("\u03b8 debe ser positivo")
            H_specific = k / theta_specific
            result_label4.config(text=(
                f"Constante k: {k:.2f}\n"
                f"H(\u03b8={theta_specific} rad): {H_specific:.2f} A/m\n"
                f"H máximo: {np.max(H):.2f} A/m\n"
                f"H mínimo: {np.min(H):.2f} A/m"
            ))
        except ValueError:
            result_label4.config(text=(
                f"Constante k: {k:.2f}\n"
                f"H máximo: {np.max(H):.2f} A/m\n"
                f"H mínimo: {np.min(H):.2f} A/m"
            ))

    except ValueError as e:
        tk.messagebox.showerror("Error", f"Entrada no válida: {e}")




#INTERFAZ DEL PROGRAMA

# Ventana principal
ventana = tk.Tk()
ventana.title("Aplicación con Pestañas")
ventana.geometry("1000x700")

# Estilo elegante usando ttk
style = ttk.Style()
style.theme_use("clam")  # Puedes cambiar "clam" por otros temas como "default", "alt", etc.

# Estilo para las pestañas
style.configure('TNotebook.Tab', background='lightblue', foreground='black', padding=(5, 1))
style.map('TNotebook.Tab', background=[('selected', 'blue')], foreground=[('selected', 'white')])

# Estilo para los marcos
style.configure('TFrame', background='lightgrey')

# Crear el Notebook (pestañas)
notebook = ttk.Notebook(ventana, style='TNotebook')
notebook.pack(fill="both", expand=True)

# Primera pestaña: Calculadora de Campo Magnético
tab1 = ttk.Frame(notebook, style='TFrame')
notebook.add(tab1, text="Calculadora de Magnitud e Intensidad CM")

# Configuración de la primera pestaña
ttk.Label(tab1, text="Calculadora de Magnitud e Intensidad del Campo Magnético", font=("Arial", 16, "bold"), background='lightgrey').pack(pady=10)

# Formulario
frame_formulario = ttk.Frame(tab1, style='TFrame')
frame_formulario.pack(pady=10, side="top", fill="x")

ttk.Label(frame_formulario, text="Ingrese el valor de a (en mm):", background='lightgrey').grid(row=0, column=0, padx=10, pady=5)
entry_a = ttk.Entry(frame_formulario, width=20)
entry_a.grid(row=0, column=1, padx=10, pady=5)

ttk.Label(frame_formulario, text="Seleccione el punto:", background='lightgrey').grid(row=1, column=0, padx=10, pady=5)
seleccion_punto = ttk.Combobox(frame_formulario, values=["P1", "P2", "P3"], state="readonly", width=17)
seleccion_punto.grid(row=1, column=1, padx=10, pady=5)
seleccion_punto.set("P1")

# Botón calcular
boton_calcular = ttk.Button(tab1, text="Calcular", command=calcular)
boton_calcular.pack(pady=10)

# Marco para resultados de texto
frame_resultados = ttk.LabelFrame(tab1, text="Resultados", style='TFrame')
frame_resultados.pack(side="left", padx=10, pady=10, fill="both", expand=True)

text_resultados = tk.Text(frame_resultados, wrap="word", font=("Arial", 10), height=30, width=40)
text_resultados.pack(side="left", fill="both", expand=True)

# Marco para gráfico
frame_grafico = ttk.LabelFrame(tab1, text="Visualización Gráfica", style='TFrame')
frame_grafico.pack(side="right", padx=25, pady=25, fill="both", expand=True)

canvas = None  # Inicialmente no hay gráfico




# Segunda pestaña: Simulación del Campo Magnético
tab2 = ttk.Frame(notebook, style='TFrame')
notebook.add(tab2, text="Simulacion del Campo Magnetico")

# Configuración de la segunda pestaña
ttk.Label(tab2, text="Simulación del Campo Magnético", font=("Arial", 16, "bold"), background='lightgrey').pack(pady=10)

# Marco para la entrada de datos
frame_input = ttk.Frame(tab2, padding="10", style='TFrame')
frame_input.pack(side=tk.LEFT, fill=tk.Y)

ttk.Label(frame_input, text="Corriente (I, A):", background='lightgrey').grid(row=0, column=0, sticky=tk.W, pady=5)
entry_corriente = ttk.Entry(frame_input)
entry_corriente.grid(row=0, column=1, pady=5)

ttk.Label(frame_input, text="Radio mínimo (r_min, m):", background='lightgrey').grid(row=1, column=0, sticky=tk.W, pady=5)
entry_r_min = ttk.Entry(frame_input)
entry_r_min.grid(row=1, column=1, pady=5)

ttk.Label(frame_input, text="Radio máximo (r_max, m):", background='lightgrey').grid(row=2, column=0, sticky=tk.W, pady=5)
entry_r_max = ttk.Entry(frame_input)
entry_r_max.grid(row=2, column=1, pady=5)

btn_calcular = ttk.Button(frame_input, text="Calcular y Graficar", command=calcular_graficar)
btn_calcular.grid(row=3, column=0, columnspan=2, pady=10)

resultado_texto = tk.StringVar()
resultado_label = ttk.Label(frame_input, textvariable=resultado_texto, foreground="green", background='lightgrey')
resultado_label.grid(row=4, column=0, columnspan=2, pady=10)

# Lienzo para las gráficas
frame_graph = ttk.Frame(tab2, padding="10", style='TFrame')
frame_graph.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

fig, ax1 = plt.subplots(figsize=(5, 4))
canvas_graph = FigureCanvasTkAgg(fig, master=frame_graph)
canvas_graph.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

canvas_conductor = tk.Canvas(frame_graph, width=500, height=500, bg="white")
canvas_conductor.pack(side=tk.BOTTOM, pady=10)




# Tercera pestaña: Simulación del Campo Magnético H
tab3 = ttk.Frame(notebook, style='TFrame')
notebook.add(tab3, text="Simulacion del Campo Magnetico H")

# Configuración de la tercera pestaña
ttk.Label(tab3, text="Simulación del Campo Magnético H", font=("Arial", 16, "bold"), background='lightgrey').pack(pady=10)

# Marco para la entrada de datos
frame_input3 = ttk.Frame(tab3, padding="10", style='TFrame')
frame_input3.pack(side=tk.LEFT, fill=tk.Y)

# Etiquetas y campos de entrada
ttk.Label(frame_input3, text="Corriente (I, A):", background='lightgrey').grid(row=0, column=0, sticky=tk.W, pady=5)
entry_corriente3 = ttk.Entry(frame_input3)
entry_corriente3.grid(row=0, column=1, pady=5)

ttk.Label(frame_input3, text="Radio (R, m):", background='lightgrey').grid(row=1, column=0, sticky=tk.W, pady=5)
entry_radio3 = ttk.Entry(frame_input3)
entry_radio3.grid(row=1, column=1, pady=5)

# Botón para calcular y graficar
btn_calcular3 = ttk.Button(frame_input3, text="Calcular y Graficar", command=calcular_graficar3)
btn_calcular3.grid(row=2, column=0, columnspan=2, pady=10)

# Apartado para mostrar resultados
ttk.Label(frame_input3, text="Resultados:", background='lightgrey').grid(row=3, column=0, sticky=tk.W, pady=5)
result_text3 = tk.StringVar()
result_label3 = ttk.Label(frame_input3, textvariable=result_text3, relief="solid", padding=10, background='white')
result_label3.grid(row=4, column=0, columnspan=2, pady=5)

# Lienzo para las gráficas
frame_graph3 = ttk.Frame(tab3, padding="10", style='TFrame')
frame_graph3.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

fig3, ax3 = plt.subplots(figsize=(6, 5))
canvas_graph3 = FigureCanvasTkAgg(fig3, master=frame_graph3)
canvas_graph3.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)




# Cuarta pestaña: Simulación del Campo Magnético H con θ
tab4 = ttk.Frame(notebook, style='TFrame')
notebook.add(tab4, text="Simulacion del Campo Magnetico H con \u03b8")

# Configuración de la cuarta pestaña
ttk.Label(tab4, text="Simulación del Campo Magnético H con \u03b8 especifico", font=("Arial", 16, "bold"), background='lightgrey').pack(pady=10)

# Marco para la entrada de datos
frame_input4 = ttk.Frame(tab4, padding="10", style='TFrame')
frame_input4.pack(side=tk.LEFT, fill=tk.Y)

# Etiquetas y campos de entrada
ttk.Label(frame_input4, text="Corriente (I, A):", background='lightgrey').grid(row=0, column=0, sticky=tk.W, pady=5)
entry_corriente4 = ttk.Entry(frame_input4)
entry_corriente4.grid(row=0, column=1, pady=5)

ttk.Label(frame_input4, text="Radio (R, m):", background='lightgrey').grid(row=1, column=0, sticky=tk.W, pady=5)
entry_radio4 = ttk.Entry(frame_input4)
entry_radio4.grid(row=1, column=1, pady=5)

ttk.Label(frame_input4, text="Ángulo específico (\u03b8, rad):", background='lightgrey').grid(row=2, column=0, sticky=tk.W, pady=5)
entry_theta4 = ttk.Entry(frame_input4)
entry_theta4.grid(row=2, column=1, pady=5)

# Botón para calcular y graficar
btn_calcular4 = ttk.Button(frame_input4, text="Calcular y Graficar", command=calcular_graficar4)
btn_calcular4.grid(row=3, column=0, columnspan=2, pady=10)

# Lienzo para las gráficas
frame_graph4 = ttk.Frame(tab4, padding="10", style='TFrame')
frame_graph4.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

fig4, ax4 = plt.subplots(figsize=(7, 5))
canvas_graph4 = FigureCanvasTkAgg(fig4, master=frame_graph4)
canvas_graph4.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# Etiqueta para mostrar resultados
result_label4 = ttk.Label(frame_input4, text="", anchor="w", justify="left", background='white', padding=10)
result_label4.grid(row=4, column=0, columnspan=2, pady=10)




# Inicia la aplicación
ventana.mainloop()





#EJEMPLOS

#PROGRAMA 2

#I=3A, r_min= 1m, r_max=5m
#Resultados:
#Constante k = 0.4775 A·m
#H_max = 0.4775 A/m (en r_min = 1.0 m)
#H_min = 0.0955 A/m (en r_max = 5.0 m)


