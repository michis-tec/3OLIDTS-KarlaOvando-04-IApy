import tkinter as tk
from tkinter import messagebox


# ---------- FUNCIONES ----------
def limpiar_campos():
    """Limpia todas las entradas del formulario"""
    tbNombre.delete(0, tk.END) 
    tbApellidos.delete(0, tk.END)
    tbEdad.delete(0, tk.END)
    tbEstatura.delete(0, tk.END)
    tbTelefono.delete(0, tk.END)
    var_genero.set(0)   


def borrar_fun():
    """Llama a la funcion limpiar directamente (alias)"""
    limpiar_campos()


def guardar_valores():
    """Guarda los datos en archivo de texto despues de validarlos"""
    nombres = tbNombre.get().strip()
    apellidos = tbApellidos.get().strip()
    edad = tbEdad.get().strip()
    estatura = tbEstatura.get().strip()
    telefono = tbTelefono.get().strip()

    # Validaciones basicas
    if not nombres or not apellidos or not edad or not estatura or not telefono:
        messagebox.showwarning("Atencion", "Todos los campos son obligatorios.")
        return
    
    if not edad.isdigit():
        messagebox.showwarning("Atencion", "La edad debe ser un numero entero.")
        return
    
    if not telefono.isdigit():
        messagebox.showwarning("Atencion", "El telefono debe contener solo numeros.")
        return

    genero = "No especificado"
    if var_genero.get() == 1:
        genero = "Hombre"
    elif var_genero.get() == 2:
        genero = "Mujer"

    # Texto formateado
    datos = (
        f"Nombres: {nombres}\n"
        f"Apellidos: {apellidos}\n"
        f"Edad: {edad} anios\n"
        f"Estatura: {estatura}\n"
        f"Telefono: {telefono}\n"
        f"Genero: {genero}"
    )

    # Guardar en archivo
    with open("3O2025Datos.txt", "a", encoding="utf-8") as archivo:
        archivo.write(datos + "\n" + "-"*40 + "\n")

    messagebox.showinfo("Informacion", "Datos guardados con exito:\n\n" + datos)
    limpiar_campos()


# ---------- VENTANA PRINCIPAL ----------
ventana = tk.Tk()
ventana.geometry("450x550")
ventana.title("Formulario VR.02")
ventana.config(bg="#f4f4f9")


# ---------- VARIABLES ----------
var_genero = tk.IntVar()


# ---------- ETIQUETAS Y CAMPOS ----------
fuente_label = ("Arial", 11, "bold")
fuente_entry = ("Arial", 11)

tk.Label(ventana, text="Nombre:", bg="#f4f4f9", font=fuente_label).pack(pady=5)
tbNombre = tk.Entry(ventana, font=fuente_entry)
tbNombre.pack(pady=5, fill="x", padx=20)

tk.Label(ventana, text="Apellidos:", bg="#f4f4f9", font=fuente_label).pack(pady=5)
tbApellidos = tk.Entry(ventana, font=fuente_entry)
tbApellidos.pack(pady=5, fill="x", padx=20)

tk.Label(ventana, text="Telefono:", bg="#f4f4f9", font=fuente_label).pack(pady=5)
tbTelefono = tk.Entry(ventana, font=fuente_entry)
tbTelefono.pack(pady=5, fill="x", padx=20)

tk.Label(ventana, text="Edad:", bg="#f4f4f9", font=fuente_label).pack(pady=5)
tbEdad = tk.Entry(ventana, font=fuente_entry)
tbEdad.pack(pady=5, fill="x", padx=20)

tk.Label(ventana, text="Estatura:", bg="#f4f4f9", font=fuente_label).pack(pady=5)
tbEstatura = tk.Entry(ventana, font=fuente_entry)
tbEstatura.pack(pady=5, fill="x", padx=20)

tk.Label(ventana, text="Genero:", bg="#f4f4f9", font=fuente_label).pack(pady=5)
rbHombre = tk.Radiobutton(ventana, text="Hombre", variable=var_genero, value=1, bg="#f4f4f9")
rbHombre.pack()
rbMujer = tk.Radiobutton(ventana, text="Mujer", variable=var_genero, value=2, bg="#f4f4f9")
rbMujer.pack()


# ---------- BOTONES ----------
frame_botones = tk.Frame(ventana, bg="#f4f4f9")
frame_botones.pack(pady=20)

btnBorrar = tk.Button(frame_botones, text="Borrar valores", command=borrar_fun, bg="#ff6666", fg="white", width=15)
btnBorrar.grid(row=0, column=0, padx=10)

btnGuardar = tk.Button(frame_botones, text="Guardar", command=guardar_valores, bg="#4caf50", fg="white", width=15)
btnGuardar.grid(row=0, column=1, padx=10)


# ---------- MAINLOOP ----------
ventana.mainloop()
