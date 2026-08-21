# Simulador de Campo Magnético H — Ley de Ampère / Biot-Savart

Aplicación de escritorio en Python (Tkinter + Matplotlib) que calcula y grafica la
**intensidad de campo magnético (H)** generada por conductores rectos paralelos y
por arcos de corriente, aplicando la ley de Ampère y la ley de Biot-Savart.

Proyecto desarrollado originalmente para el curso de Física 3 (Electromagnetismo)
de Ingeniería en Telemática — Universidad Distrital Francisco José de Caldas.

---

## Contenido

- [Descripción](#descripción)
- [Capturas](#capturas)
- [Funcionalidades](#funcionalidades)
- [Fundamento físico](#fundamento-físico)
- [Instalación](#instalación)
- [Uso](#uso)
- [Estructura del proyecto](#estructura-del-proyecto)
- [Autor](#autor)

## Descripción

El programa reúne, en una sola interfaz gráfica con pestañas, distintos escenarios
clásicos de campo magnetostático:

1. **Tres conductores paralelos** ubicados en los vértices de un cuadrado, con
   evaluación de H (magnitud y dirección) en tres puntos distintos por superposición
   vectorial.
2. **Un conductor recto infinito**, con la variación de H respecto a la distancia
   radial r.
3. **Un arco de corriente circular**, con la variación de H respecto al ángulo θ
   subtendido.
4. La misma evaluación angular del punto 3, pero con evaluación puntual en un θ
   específico marcado sobre la gráfica.

## Capturas

> `assets/tab1.png`
> `assets/tab2.png`
> `assets/tab3.png`
> `assets/tab4.png`

## Funcionalidades

- Cálculo vectorial de H por superposición para 3 conductores paralelos.
- Visualización gráfica de la geometría y los vectores de campo resultantes.
- Gráficas interactivas de H(r) y H(θ) con Matplotlib, con zoom y barra de
  herramientas de navegación.
- Evaluación puntual de H en un radio o ángulo específico, con marcado en la gráfica.
- Interfaz con tema oscuro personalizado.

## Fundamento físico

| Escenario | Fórmula aplicada | Notas |
|---|---|---|
| Conductor recto infinito | `H = I / (2πr)` | Ley de Ampère. Dirección perpendicular al vector radial, siguiendo la regla de la mano derecha. |
| Superposición de 3 conductores | `H_total = Σ Hᵢ` (suma vectorial) | Componentes en x, y a partir de la magnitud y el ángulo de cada H individual. |
| Arco de corriente circular | `H(θ) = I·θ / (4π·R)` | Campo en el centro de un arco que subtiende un ángulo θ. En θ = 2π (espira cerrada) se reduce correctamente al resultado clásico `H = I / (2R)`. |

## Instalación

```bash
git clone https://github.com/Miguelangelbarrera1999/Simulador_Campo_Magnético_H_Ley_Ampère_Biot-Savart.git
cd <nombre-del-repo>
python -m venv .venv
source .venv/bin/activate      # En Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

> **Nota:** `tkinter` es parte de la librería estándar de Python y no se instala con
> `pip`. En Linux, si tu distribución no lo trae por defecto, instálalo aparte (ver
> comentarios en `requirements.txt`).

## Uso

```bash
python campo_magnetico_app.py
```

Esto abre la interfaz gráfica. Cada pestaña permite ingresar los parámetros
(corriente, distancias, ángulos) y presionar **"Calcular y Graficar"** para ver
los resultados numéricos y su representación gráfica.

## Estructura del proyecto

```
.
├── campo_magnetico_app.py   # Aplicación principal (punto de entrada)
├── requirements.txt
├── README.md
└── assets/                  # Diagramas y capturas de pantalla
```

## Autor

**Miguel Angel Barrera Tamayo** — Ingeniería en Telemática, Universidad Distrital Francisco José
de Caldas.
