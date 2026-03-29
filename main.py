# This is a sample Python script.

# Press Ctrl+F5 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.


# Aplicación GUI de Lista de Tareas (versión simple)
# Descripción general:
# Esta aplicación permite gestionar una lista de tareas mediante una interfaz gráfica.
# El usuario puede añadir, marcar como completadas y eliminar tareas utilizando eventos.

import tkinter as tk
from tkinter import messagebox

# -----------------------------
# Funciones (Lógica de la aplicación)
# -----------------------------

# Función para agregar una nueva tarea a la lista
def agregar_tarea(event=None):
    # Obtener el texto ingresado por el usuario
    tarea = entry.get()

    # Validar que no esté vacío
    if tarea == "":
        messagebox.showwarning("Aviso", "Escribe una tarea")
        return

    # Insertar la tarea en la lista visual
    listbox.insert(tk.END, tarea)

    # Limpiar el campo de entrada
    entry.delete(0, tk.END)


# Función para marcar una tarea como completada
def marcar_completada():
    try:
        # Obtener índice de la tarea seleccionada
        index = listbox.curselection()[0]
        texto = listbox.get(index)

        # Verificar si ya está marcada
        if not texto.startswith("✔ "):
            # Reemplazar el texto agregando un indicador visual
            listbox.delete(index)
            listbox.insert(index, "✔ " + texto)
    except:
        # Manejo de error si no hay selección
        messagebox.showwarning("Aviso", "Selecciona una tarea")


# Función para eliminar una tarea de la lista
def eliminar_tarea():
    try:
        # Obtener índice de la tarea seleccionada
        index = listbox.curselection()[0]

        # Eliminar la tarea
        listbox.delete(index)
    except:
        # Manejo de error si no hay selección
        messagebox.showwarning("Aviso", "Selecciona una tarea")


# -----------------------------
# Interfaz Gráfica (GUI)
# -----------------------------

# Crear ventana principal
root = tk.Tk()
root.title("Lista de Tareas")
root.geometry("350x350")

# Campo de entrada de texto para nuevas tareas
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# Asociación del evento "Enter" con la función agregar_tarea
entry.bind("<Return>", agregar_tarea)

# Botón para añadir tareas
btn_agregar = tk.Button(root, text="Añadir Tarea", command=agregar_tarea)
btn_agregar.pack(pady=5)

# Botón para marcar tareas como completadas
btn_completar = tk.Button(root, text="Marcar como Completada", command=marcar_completada)
btn_completar.pack(pady=5)

# Botón para eliminar tareas
btn_eliminar = tk.Button(root, text="Eliminar Tarea", command=eliminar_tarea)
btn_eliminar.pack(pady=5)

# Lista donde se muestran las tareas
listbox = tk.Listbox(root, width=40, height=10)
listbox.pack(pady=10)

# Evento opcional: doble clic para marcar como completada
listbox.bind("<Double-Button-1>", lambda e: marcar_completada())

# -----------------------------
# Ejecución de la aplicación
# -----------------------------

# Inicia el bucle principal de la interfaz gráfica
root.mainloop()

