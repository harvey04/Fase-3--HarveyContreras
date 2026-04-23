import tkinter as tk
from tkinter import ttk, messagebox
from collections import deque
from tkcalendar import DateEntry


class Afiliado:
    def __init__(self, tipo_id, numero_id, nombre, ingresos, servicio, modalidad, fecha):
        self.tipo_id = tipo_id
        self.numero_id = numero_id
        self.nombre = nombre
        self.ingresos = float(ingresos)
        self.servicio = servicio
        self.modalidad = modalidad
        self.fecha = fecha
        self.tarifa = self.calcular_tarifa()

    def calcular_tarifa(self):
        ingreso = self.ingresos

        if self.modalidad == "Empleado":
            if ingreso <= 2000000:
                tarifa = 45000
            elif ingreso <= 3000000:
                tarifa = 60000
            elif ingreso <= 4000000:
                tarifa = 75000
            elif ingreso <= 5000000:
                tarifa = 90000
            else:
                tarifa = 150000
        else:
            if ingreso <= 2000000:
                tarifa = 10000
            elif ingreso <= 3000000:
                tarifa = 20000
            elif ingreso <= 4000000:
                tarifa = 30000
            elif ingreso <= 5000000:
                tarifa = 40000
            else:
                tarifa = 80000


        if self.servicio == "Ingreso a parque":
            tarifa += 2500
        elif self.servicio == "Curso de formación":
            tarifa += 7500
        elif self.servicio == "Paquete de viaje":
            tarifa += 10000
        elif self.servicio == "Medicina preventiva":
            tarifa += ingreso * 0.1

        return tarifa


class EstructuraDatos:
    def __init__(self):
        self.pila = []
        self.cola = deque()
        self.lista = []

    def agregar(self, tipo, afiliado):
        if tipo == "Pila":
            self.pila.append(afiliado)
        elif tipo == "Cola":
            self.cola.append(afiliado)
        elif tipo == "Lista":
            self.lista.append(afiliado)

    def eliminar(self, tipo, id_buscar=None):
        if tipo == "Pila" and self.pila:
            return self.pila.pop()
        elif tipo == "Cola" and self.cola:
            return self.cola.popleft()
        elif tipo == "Lista":
            for a in self.lista:
                if a.numero_id == id_buscar:
                    self.lista.remove(a)
                    return a
        return None

    def reporte(self, tipo):
        if tipo == "Pila":
            return sum(a.tarifa for a in self.pila)
        elif tipo == "Cola":
            return len(self.cola)
        elif tipo == "Lista":
            if len(self.lista) == 0:
                return 0
            return sum(a.ingresos for a in self.lista) / len(self.lista)


estructura = EstructuraDatos()


def login():
    if entry_pass.get() == "Caja":
        root_login.destroy()
        abrir_app()
    else:
        messagebox.showerror("Error", "Contraseña incorrecta")


def acerca():
    messagebox.showinfo("Acerca de", "Curso: Estructura de Datos\nEstudiante: Harvey Alexnder Contreras Gonzalez\nGrupo: 301305_228")


root_login = tk.Tk()
root_login.title("Login - Compensándote")

tk.Label(root_login, text="Contraseña").pack()
entry_pass = tk.Entry(root_login, show="*")
entry_pass.pack()

tk.Button(root_login, text="Ingresar", command=login).pack()
tk.Button(root_login, text="Acerca de", command=acerca).pack()
tk.Button(root_login, text="Salir", command=root_login.destroy).pack()


def abrir_app():
    app = tk.Tk()
    app.title("Caja Compensándote – Control de Afiliados")

    # Variables
    tipo_estructura = tk.StringVar()
    tipo_id = tk.StringVar()
    numero_id = tk.StringVar()
    nombre = tk.StringVar()
    ingresos = tk.StringVar()
    servicio = tk.StringVar()
    modalidad = tk.StringVar()
    tarifa = tk.StringVar()

    # Campos
    ttk.Combobox(app, textvariable=tipo_estructura, values=["Pila", "Cola", "Lista"]).pack()
    ttk.Label(app, text="Tipo de documento").pack()
    ttk.Combobox(app, textvariable=tipo_id, values=["CC", "CE", "NUIP", "PAS"]).pack()
    ttk.Label(app, text="Número de documento").pack()
    tk.Entry(app, textvariable=numero_id).pack()
    ttk.Label(app, text="Nombre").pack()
    tk.Entry(app, textvariable=nombre).pack()
    ttk.Label(app, text="Ingresos mensuales").pack()
    tk.Entry(app, textvariable=ingresos).pack()
    tk.Label(app, text="Servicio").pack()
    ttk.Combobox(app, textvariable=servicio, values=[
        "Subsidio de desempleo",
        "Ingreso a parque",
        "Curso de formación",
        "Paquete de viaje",
        "Medicina preventiva"
    ]).pack()

    tk.Radiobutton(app, text="Empleado", variable=modalidad, value="Empleado").pack()
    tk.Radiobutton(app, text="Independiente", variable=modalidad, value="Independiente").pack()

    DateEntry(app).pack()

    tk.Entry(app, textvariable=tarifa, state="readonly").pack()

    # Tabla
    tree = ttk.Treeview(app, columns=("ID", "Nombre", "Tarifa"), show="headings")
    tree.heading("ID", text="ID")
    tree.heading("Nombre", text="Nombre")
    tree.heading("Tarifa", text="Tarifa")
    tree.pack()

    # Funciones
    def calcular():
        try:
            a = Afiliado(tipo_id.get(), int(numero_id.get()), nombre.get(),
                         float(ingresos.get()), servicio.get(), modalidad.get(), "hoy")
            tarifa.set(str(int(a.tarifa)))
        except:
            messagebox.showerror("Error", "Datos inválidos")

    def registrar():
        try:
            a = Afiliado(tipo_id.get(), int(numero_id.get()), nombre.get(),
                         float(ingresos.get()), servicio.get(), modalidad.get(), "hoy")
            estructura.agregar(tipo_estructura.get(), a)
            tree.insert("", "end", values=(a.numero_id, a.nombre, int(a.tarifa)))
        except:
            messagebox.showerror("Error", "Complete los datos")

    def eliminar():
        tipo = tipo_estructura.get()
        if tipo == "Lista":
            idb = int(numero_id.get())
            estructura.eliminar(tipo, idb)
        else:
            estructura.eliminar(tipo)

        for item in tree.get_children():
            tree.delete(item)

    def reporte():
        r = estructura.reporte(tipo_estructura.get())
        messagebox.showinfo("Reporte", str(r))

    # Botones
    tk.Button(app, text="Calcular Tarifa", command=calcular).pack()
    tk.Button(app, text="Registrar", command=registrar).pack()
    tk.Button(app, text="Eliminar", command=eliminar).pack()
    tk.Button(app, text="Reporte", command=reporte).pack()
    tk.Button(app, text="Salir", command=app.destroy).pack()

    app.mainloop()


root_login.mainloop()