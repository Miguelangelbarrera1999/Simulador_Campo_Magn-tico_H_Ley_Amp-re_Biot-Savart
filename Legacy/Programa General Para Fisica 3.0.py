import math
import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg, NavigationToolbar2Tk
import matplotlib.pyplot as plt
import numpy as np




####################################################################################################################################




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
        ax.plot(x, y, 'ko', label=conductor)
        ax.text(x, y, conductor, fontsize=10, color="black", ha="center")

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
    colores = ["orange", "green", "purple"]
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
    #plt.tight_layout()
    #plt.show()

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
        ax1.plot(r, H, label=f"H(r) = {k:.2f} / r", color='purple')
        ax1.set_title("Campo Magnético H en función de r")
        ax1.set_xlabel("Distancia r (m)")
        ax1.set_ylabel("Campo Magnético H (A/m)")
        ax1.grid(True)
        ax1.legend()

        # Dibuja la representación del conductor y el campo magnético
        #canvas_conductor.delete("all")  # Limpia el canvas
        canvas_width, canvas_height = 500, 500  # Aumentamos el tamaño
        center_x, center_y = canvas_width // 2, canvas_height // 2
        radius_increment = int(400 * (r_max - r_min) / 6)  # Escala dinámica del radio

        # Dibuja el conductor
        #canvas_conductor.create_oval(
        #    center_x - 15, center_y - 15, center_x + 15, center_y + 15, fill="black"
        #)

        # Dibuja las líneas de campo magnético dinámicas
        #num_lines = 6  # Número de líneas de campo
        #for i in range(1, num_lines + 1):
        #    radius = i * radius_increment // num_lines
        #    canvas_conductor.create_oval(
        #        center_x - radius,
        #        center_y - radius,
        #        center_x + radius,
        #        center_y + radius,
        #        outline="blue",
        #    )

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
            raise ValueError("El radio debe ser positivo")

        # Constante k (mismo cálculo que en el programa 3)
        k = I / R

        # Genera los valores de theta y calcula H
        theta = np.linspace(0.1, 2 * np.pi, 100)  # Evita división por cero en theta
        H = k / theta

        # Limpia el área de graficación antes de graficar
        ax3.clear()
        ax3.plot(theta, H, label=f"H(\u03b8) = {k:.2f} / \u03b8", color='magenta')
        ax3.set_title("Campo Magnético H en función de \u03b8")
        ax3.set_xlabel("Ángulo \u03b8 (radianes)")
        ax3.set_ylabel("Campo Magnético H (A/m)")
        ax3.set_xticks([0, np.pi/2, np.pi, 3*np.pi/2, 2*np.pi])
        ax3.set_xticklabels(['0', '$\pi/2$', '$\pi$', '$3\pi/2$', '$2\pi$'])
        ax3.grid(True)
        ax3.legend()

        # Actualiza la gráfica en el lienzo de Matplotlib
        canvas_graph3.draw()

        # Calcula H para un ángulo específico si se ingresó
        try:
            theta_specific = float(entry_theta3.get())
            if theta_specific <= 0:
                raise ValueError("\u03b8 debe ser positivo")
            H_specific = k / theta_specific
            result_label3.config(text=(
                f"Constante k: {k:.2f}\n"
                f"H(\u03b8={theta_specific} rad): {H_specific:.2f} A/m\n"
                f"H máximo: {np.max(H):.2f} A/m\n"
                f"H mínimo: {np.min(H):.2f} A/m"
            ))
        except ValueError:
            result_label3.config(text=(
                f"Constante k: {k:.2f}\n"
                f"H máximo: {np.max(H):.2f} A/m\n"
                f"H mínimo: {np.min(H):.2f} A/m"
            ))

    except ValueError as e:
        tk.messagebox.showerror("Error", f"Entrada no válida: {e}")



#########################################################################################################################


# Ventana principal
ventana = tk.Tk()
ventana.title("Programa de Campo Magnético")
ventana.geometry("900x650")
ventana.configure(bg="#f4f4f9")

# Crear un contenedor principal con un borde distintivo
frame_principal = ttk.Frame(ventana, padding="15", style="TFrame")
frame_principal.pack(fill="both", expand=True, padx=10, pady=10)

# Crear Notebook (pestañas) con un diseño renovado
notebook = ttk.Notebook(frame_principal)
notebook.pack(fill="both", expand=True)

#Estilos
style = ttk.Style()
style.theme_use("clam")
style.configure("TNotebook", background="#ffebf0")  # Rosa claro para el fondo del Notebook
style.configure("TNotebook.Tab", padding=(10, 5), font=("Arial", 10, "bold"), background="#ffccf2", foreground="#000000")  # Rosado para las pestañas
style.map("TNotebook.Tab", background=[("selected", "#f78fb3")])  # Rosa más intenso para la pestaña seleccionada
style.configure("TFrame", background="#fff0f5")  # Rosa pálido para los marcos
style.configure("TLabel", background="#fff0f5", font=("Arial", 10))  # Rosa pálido para las etiquetas
style.configure("TButton", background="#ff69b4", foreground="white", font=("Arial", 10, "bold"))  # Rosa fuerte para los botones
style.map("TButton", background=[("active", "#ff1493")])  # Rosa intenso para el botón cuando se activa




# Pestaña 1: Calculadora Ley de Ampere
tab1 = ttk.Frame(notebook)
notebook.add(tab1, text="Campo Magnético")

header1 = ttk.Label(tab1, text="Campo Magnético Ley de Ampere", font=("Arial", 14, "bold"), background="#ffebf0", foreground="#ff1493")  # Colores de fondo y texto
header1.pack(pady=10)

# Subrayado del título
canvas_titulo = tk.Canvas(tab1, width=400, height=2, bg="#ff1493", highlightthickness=0)
canvas_titulo.pack(pady=(0, 10))
canvas_titulo.create_line(0, 1, 400, 1, fill="#ff1493")

form_frame1 = ttk.Frame(tab1, padding="10")
form_frame1.pack(side="top", fill="x", padx=20)

# Campos de entrada
entry_frame1 = ttk.Frame(form_frame1)
entry_frame1.pack(side="top", fill="x", expand=True, padx=20, pady=10)  # Centra el contenedor

lbl_a = ttk.Label(entry_frame1, text="Valor de a (mm):")
lbl_a.pack(side="top", pady=5)  # Centra la etiqueta

entry_a = ttk.Entry(entry_frame1, width=20)
entry_a.pack(side="top", pady=5)  # Centra la entrada

lbl_punto = ttk.Label(entry_frame1, text="Punto:")
lbl_punto.pack(side="top", pady=5)  # Centra la etiqueta

seleccion_punto = ttk.Combobox(entry_frame1, values=["P1", "P2", "P3"], state="readonly")
seleccion_punto.pack(side="top", pady=5)  # Centra la selección

seleccion_punto.set("P1")

btn_calcular = ttk.Button(tab1, text="Calcular", command=calcular)
btn_calcular.pack(pady=15)

# Resultados y Gráficos
# Estilo del marco de Resultados
resultados_frame1 = ttk.LabelFrame(tab1, text="Resultados", padding="5")
style.configure("TLabelFrame", font=("Arial", 12, "bold"))
style.configure("TLabelFrame.Label",  foreground="white", font=("Arial", 12, "bold"))
resultados_frame1.pack(side="top", fill="x", expand=False, padx=10, pady=10)

# Estilo del texto en el marco de Resultados
text_resultados = tk.Text(resultados_frame1, height=10, wrap="word", fg="#ff1493", font=("Arial", 15))
text_resultados.pack(fill="both", expand=True)


frame_grafico = ttk.LabelFrame(tab1, text="Visualización Gráfica", padding="5")
frame_grafico.pack(side="top", fill="both", expand=True, padx=20, pady=30)  # Ocupa el resto del espacio

canvas = None




# Pestaña 2: Simulación de Campo Magnético
tab2 = ttk.Frame(notebook)
notebook.add(tab2, text="Campo H en funcion de r")

header2 = ttk.Label(tab2, text="Campo Magnético H en función de r", font=("Arial", 14, "bold"), background="#ffebf0", foreground="#ff1493")  # Colores de fondo y texto
header2.pack(pady=10)

# Subrayado del título
canvas_titulo = tk.Canvas(tab2, width=400, height=2, bg="#ff1493", highlightthickness=0)
canvas_titulo.pack(pady=(0, 10))
canvas_titulo.create_line(0, 1, 400, 1, fill="#ff1493")

form_frame1 = ttk.Frame(tab1, padding="10")
form_frame1.pack(side="top", fill="x", padx=20)

input_frame2 = ttk.Frame(tab2, padding="10")
input_frame2.pack(side="left", fill="y", padx=20, pady=10)

lbl_i = ttk.Label(input_frame2, text="Corriente (I, A):")
lbl_i.grid(row=0, column=0, padx=5, pady=5, sticky="w")
entry_corriente = ttk.Entry(input_frame2)
entry_corriente.grid(row=0, column=1, padx=5, pady=5)

lbl_r_min = ttk.Label(input_frame2, text="Radio mínimo (r_min, m):")
lbl_r_min.grid(row=1, column=0, padx=5, pady=5, sticky="w")
entry_r_min = ttk.Entry(input_frame2)
entry_r_min.grid(row=1, column=1, padx=5, pady=5)

lbl_r_max = ttk.Label(input_frame2, text="Radio máximo (r_max, m):")
lbl_r_max.grid(row=2, column=0, padx=5, pady=5, sticky="w")
entry_r_max = ttk.Entry(input_frame2)
entry_r_max.grid(row=2, column=1, padx=5, pady=5)

btn_calcular2 = ttk.Button(input_frame2, text="Graficar", command=calcular_graficar)
btn_calcular2.grid(row=3, column=0, columnspan=2, pady=10)

resultado_texto = tk.StringVar()

# Etiqueta para mostrar resultados
resultado_label = ttk.Label(input_frame2, textvariable=resultado_texto, text="", anchor="w", justify="left", background='white', padding=10)
resultado_label.grid(row=4, column=0, columnspan=2, pady=10)

visual_frame2 = ttk.Frame(tab2, padding="10")
visual_frame2.pack(side="right", fill="both", expand=True)

fig, ax1 = plt.subplots(figsize=(5, 4))
canvas_graph = FigureCanvasTkAgg(fig, master=visual_frame2)
canvas_graph.get_tk_widget().pack(fill="both", expand=True)

#canvas_conductor = tk.Canvas(frame_graph, width=500, height=500, bg="white")
#canvas_conductor.pack(side=tk.BOTTOM, pady=10)




# Tercera pestaña: Simulación del Campo Magnético H con θ
tab3 = ttk.Frame(notebook, style='TFrame')
notebook.add(tab3, text="Campo Magnetico H con \u03b8")

header3 = ttk.Label(tab3, text="Campo Magnetico H con \u03b8", font=("Arial", 14, "bold"), background="#ffebf0", foreground="#ff1493")  # Colores de fondo y texto
header3.pack(pady=10)

# Subrayado del título
canvas_titulo = tk.Canvas(tab3, width=400, height=2, bg="#ff1493", highlightthickness=0)
canvas_titulo.pack(pady=(0, 10))
canvas_titulo.create_line(0, 1, 400, 1, fill="#ff1493")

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

ttk.Label(frame_input3, text="Ángulo específico (\u03b8, rad):", background='lightgrey').grid(row=2, column=0, sticky=tk.W, pady=5)
entry_theta3 = ttk.Entry(frame_input3)
entry_theta3.grid(row=2, column=1, pady=5)

# Botón para calcular y graficar
btn_calcular4 = ttk.Button(frame_input3, text="Calcular y Graficar", command=calcular_graficar3)
btn_calcular4.grid(row=3, column=0, columnspan=2, pady=10)

# Lienzo para las gráficas
frame_graph3 = ttk.Frame(tab3, padding="10", style='TFrame')
frame_graph3.pack(side=tk.RIGHT, expand=True, fill=tk.BOTH)

fig3, ax3 = plt.subplots(figsize=(7, 5))
canvas_graph3 = FigureCanvasTkAgg(fig3, master=frame_graph3)
canvas_graph3.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=True)

# Etiqueta para mostrar resultados
result_label3 = ttk.Label(frame_input3, text="", anchor="w", justify="left", background='white', padding=10)
result_label3.grid(row=4, column=0, columnspan=2, pady=10)




# Inicia la aplicación
ventana.mainloop()

