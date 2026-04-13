import tkinter as tk
from tkinter import messagebox
import math

k = 9e9  # constante de Coulomb

class AppCoulomb:

    def __init__(self, root):
        self.root = root
        self.root.title("Superposición - Ley de Coulomb")

        self.entradas = []

        # número de cargas
        tk.Label(root, text="Número de cargas:").grid(row=0, column=0)
        self.n_entry = tk.Entry(root, width=10)
        self.n_entry.grid(row=0, column=1)

        tk.Button(root, text="Generar", command=self.generar).grid(row=0, column=2)

        self.frame = tk.Frame(root)
        self.frame.grid(row=1, column=0, columnspan=3)

        # carga objetivo
        tk.Label(root, text="q0:").grid(row=2, column=0)
        self.q0_entry = tk.Entry(root)
        self.q0_entry.grid(row=2, column=1)

        tk.Label(root, text="x0:").grid(row=3, column=0)
        self.x0_entry = tk.Entry(root)
        self.x0_entry.grid(row=3, column=1)

        tk.Label(root, text="y0:").grid(row=4, column=0)
        self.y0_entry = tk.Entry(root)
        self.y0_entry.grid(row=4, column=1)

        tk.Button(root, text="Calcular", command=self.calcular).grid(row=5, column=0, columnspan=3)

        self.resultado = tk.Label(root, text="")
        self.resultado.grid(row=6, column=0, columnspan=3)

        # área de dibujo
        self.canvas = tk.Canvas(root, width=400, height=400, bg="white")
        self.canvas.grid(row=0, column=3, rowspan=10, padx=10)

    def generar(self):
        for w in self.frame.winfo_children():
            w.destroy()

        self.entradas.clear()

        try:
            n = int(self.n_entry.get())
        except:
            messagebox.showerror("Error", "Número inválido")
            return

        for i in range(n):
            tk.Label(self.frame, text=f"Carga {i+1}:").grid(row=i, column=0)

            q = tk.Entry(self.frame, width=8)
            x = tk.Entry(self.frame, width=8)
            y = tk.Entry(self.frame, width=8)

            q.grid(row=i, column=1)
            x.grid(row=i, column=2)
            y.grid(row=i, column=3)

            self.entradas.append((q, x, y))

    def calcular(self):
        try:
            q0 = float(self.q0_entry.get())
            x0 = float(self.x0_entry.get())
            y0 = float(self.y0_entry.get())
        except:
            messagebox.showerror("Error", "Datos de q0 inválidos")
            return

        Fx_total = 0
        Fy_total = 0
        cargas = []

        for q_e, x_e, y_e in self.entradas:
            try:
                q = float(q_e.get())
                x = float(x_e.get())
                y = float(y_e.get())
            except:
                messagebox.showerror("Error", "Datos inválidos en cargas")
                return

            dx = x0 - x   # CORREGIDO
            dy = y0 - y   # CORREGIDO
            r = math.sqrt(dx**2 + dy**2)

            if r == 0:
                continue

            F = k * q0 * q / (r**2)

            Fx_total += F * (dx / r)
            Fy_total += F * (dy / r)

            cargas.append((q, x, y))

        F_total = math.sqrt(Fx_total**2 + Fy_total**2)

        self.resultado.config(
            text=f"Fx = {Fx_total:.2e} N   Fy = {Fy_total:.2e} N   |F| = {F_total:.2e} N"
        )

        self.dibujar(cargas, q0, x0, y0, Fx_total, Fy_total)

    def dibujar(self, cargas, q0, x0, y0, Fx, Fy):
        self.canvas.delete("all")

        ancho = 400
        alto = 400
        cx = ancho // 2
        cy = alto // 2

        escala = 60

        # ejes
        self.canvas.create_line(0, cy, ancho, cy, fill="gray")
        self.canvas.create_line(cx, 0, cx, alto, fill="gray")

        # cargas
        for q, x, y in cargas:
            px = cx + x * escala
            py = cy - y * escala

            color = "red" if q > 0 else "blue"

            self.canvas.create_oval(px-5, py-5, px+5, py+5, fill=color)
            self.canvas.create_text(px, py-10, text=f"{q}")

        # carga objetivo
        px0 = cx + x0 * escala
        py0 = cy - y0 * escala

        self.canvas.create_oval(px0-6, py0-6, px0+6, py0+6, fill="green")
        self.canvas.create_text(px0, py0-12, text="q0")

        # vector fuerza
        escala_f = 0.00001

        fx_d = Fx * escala_f
        fy_d = Fy * escala_f

        self.canvas.create_line(
            px0, py0,
            px0 + fx_d,
            py0 - fy_d,
            arrow=tk.LAST,
            width=2
        )


# ejecutar
root = tk.Tk()
app = AppCoulomb(root)
root.mainloop()