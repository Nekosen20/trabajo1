import tkinter as tk
from tkinter import ttk
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# --- FUNCIONES DE CÁLCULO Y GRAFICADO ---

def calcular_y_graficar():
    try:
        # 1. Obtener datos de los inputs
        f1 = float(entry_f1.get())
        ang1_deg = float(entry_ang1.get())
        ang2_deg = float(entry_ang2.get())
        
        # Convertir ángulos a radianes
        ang1_rad = np.radians(ang1_deg)
        ang2_rad = np.radians(ang2_deg)
        
        # 2. Cálculos físicos (Basados en tus diapositivas)
        p = (f1 * np.sin(ang1_rad)) / np.sin(ang2_rad)
        r = (f1 * np.cos(ang1_rad)) + (p * np.cos(ang2_rad))
        
        # Actualizar etiquetas de resultados
        lbl_res_p.config(text=f"P = {p:.2f} N")
        lbl_res_r.config(text=f"R = {r:.2f} N ({r/1000:.2f} kN)")
        
        # 3. Dibujar el gráfico vectorial
        ax.clear()
        
        # Configurar el plano
        ax.axhline(0, color='gray', linestyle='--', linewidth=0.8)
        ax.axvline(0, color='gray', linestyle='--', linewidth=0.8)
        
        # Componentes de los vectores (Ángulos respecto a la vertical Y)
        f1_x = f1 * np.sin(ang1_rad)
        f1_y = f1 * np.cos(ang1_rad)
        
        p_x = -p * np.sin(ang2_rad) # Negativo para equilibrar hacia la izquierda
        p_y = p * np.cos(ang2_rad)
        
        # Dibujar vectores desde el origen (0,0) con flechas (quiver)
        ax.quiver(0, 0, f1_x, f1_y, angles='xy', scale_units='xy', scale=1, color='#1f77b4', label=f'F1 ({f1}N)')
        ax.quiver(0, 0, p_x, p_y, angles='xy', scale_units='xy', scale=1, color='#ff7f0e', label=f'P ({p:.1f}N)')
        ax.quiver(0, 0, 0, r, angles='xy', scale_units='xy', scale=1, color='#2ca02c', label=f'Resultante R ({r:.1f}N)')
        
        # Líneas de proyección (estética de paralelogramo)
        ax.plot([f1_x, 0], [f1_y, r], 'k--', alpha=0.3)
        ax.plot([p_x, 0], [p_y, r], 'k--', alpha=0.3)
        
        # Ajustes visuales del gráfico
        max_val = max(f1, p, r) * 1.1
        ax.set_xlim(-max_val, max_val)
        ax.set_ylim(-max_val / 4, max_val)
        ax.set_aspect('equal')
        ax.set_title("Diagrama de Fuerzas en Equilibrio Lateral", fontsize=12, fontweight='bold', pad=10)
        ax.set_xlabel("Eje Horizontal (X) - Fuerza Lateral [N]")
        ax.set_ylabel("Eje Vertical (Y) - Fuerza Estructural [N]")
        ax.legend(loc='upper right')
        ax.grid(True, linestyle=':', alpha=0.6)
        
        # Refrescar el gráfico
        canvas.draw()
        
    except ValueError:
        lbl_res_p.config(text="Error: Ingresa números válidos")
        lbl_res_r.config(text="")

# --- INTERFAZ GRÁFICA (Tkinter) ---

root = tk.Tk()
root.title("Simulador de Equilibrio Vertical - Carrito")
root.geometry("1050x600")
root.configure(bg="#f0f2f5")

# Estilos de la interfaz
style = ttk.Style()
style.theme_use('clam')
style.configure('TLabel', background='#f0f2f5', font=('Helvetica', 10))
style.configure('TButton', font=('Helvetica', 10, 'bold'), foreground='white', background='#007bff')
style.map('TButton', background=[('active', '#0056b3')])

# PANEL IZQUIERDO: Inputs y Controles
panel_izquierdo = tk.Frame(root, bg="#f0f2f5")
panel_izquierdo.pack(side=tk.LEFT, fill=tk.Y, padx=25, pady=20)

titulo = tk.Label(panel_izquierdo, text="Cálculo de Fuerzas", font=('Helvetica', 16, 'bold'), bg="#f0f2f5", fg="#333333")
titulo.pack(anchor='w', pady=(0, 15))

# Grupo: Datos de Entrada
lbl_frame_inputs = ttk.LabelFrame(panel_izquierdo, text=" Datos del Problema ")
lbl_frame_inputs.pack(fill=tk.X, pady=5)

# Contenedor interno para dar espacio simulando padding
inner_input_frame = tk.Frame(lbl_frame_inputs, bg="#f0f2f5")
inner_input_frame.pack(padx=15, pady=15)

# Input F1
ttk.Label(inner_input_frame, text="Fuerza F1 conocida (N):").grid(row=0, column=0, sticky='w', pady=5)
entry_f1 = ttk.Entry(inner_input_frame, width=12)
entry_f1.insert(0, "1600")
entry_f1.grid(row=0, column=1, pady=5, padx=5)

# Input Ángulo F1
ttk.Label(inner_input_frame, text="Ángulo de F1 (° de la vertical):").grid(row=1, column=0, sticky='w', pady=5)
entry_ang1 = ttk.Entry(inner_input_frame, width=12)
entry_ang1.insert(0, "15")
entry_ang1.grid(row=1, column=1, pady=5, padx=5)

# Input Ángulo P
ttk.Label(inner_input_frame, text="Ángulo de P (° de la vertical):").grid(row=2, column=0, sticky='w', pady=5)
entry_ang2 = ttk.Entry(inner_input_frame, width=12)
entry_ang2.insert(0, "25")
entry_ang2.grid(row=2, column=1, pady=5, padx=5)

# Botón Calcular
btn_calcular = ttk.Button(panel_izquierdo, text="🔄 CALCULAR Y GRAFICAR", command=calcular_y_graficar)
btn_calcular.pack(fill=tk.X, pady=15)

# Grupo: Resultados
lbl_frame_resultados = ttk.LabelFrame(panel_izquierdo, text=" Resultados (Condición ΣFx = 0) ")
lbl_frame_resultados.pack(fill=tk.X, pady=5)

inner_res_frame = tk.Frame(lbl_frame_resultados, bg="#f0f2f5")
inner_res_frame.pack(padx=15, pady=15)

ttk.Label(inner_res_frame, text="Fuerza Desconocida P necesaria:", font=('Helvetica', 10, 'bold')).pack(anchor='w')
lbl_res_p = tk.Label(inner_res_frame, text="-", font=('Helvetica', 12, 'bold'), fg="#ff7f0e", bg="#ffffff", relief="solid", bd=1, width=22, pady=5)
lbl_res_p.pack(fill=tk.X, pady=(2, 10))

ttk.Label(inner_res_frame, text="Resultante Vertical Total R:", font=('Helvetica', 10, 'bold')).pack(anchor='w')
lbl_res_r = tk.Label(inner_res_frame, text="-", font=('Helvetica', 12, 'bold'), fg="#2ca02c", bg="#ffffff", relief="solid", bd=1, width=22, pady=5)
lbl_res_r.pack(fill=tk.X, pady=(2, 5))


# PANEL DERECHO: El Gráfico dinámico (Matplotlib)
panel_derecho = tk.Frame(root, bg="white", bd=2, relief="groove")
panel_derecho.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=20, pady=20)

fig, ax = plt.subplots(figsize=(5, 5), dpi=100)
canvas = FigureCanvasTkAgg(fig, master=panel_derecho)
canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

# Ejecutar el cálculo inicial por defecto
calcular_y_graficar()

root.mainloop()