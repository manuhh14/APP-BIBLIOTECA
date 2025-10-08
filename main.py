import tkinter as tk
from tkinter import ttk, messagebox

from data.DataBase import Database


class BibliotecaApp:
    def __init__(self, root):

        self.db = Database()
        self.root = root
        self.root.title(" Control de Biblioteca")
        self.root.geometry("950x500")
        self.root.config(bg="#f4f4f4")

        # Título
        tk.Label(root, text="Gestión de Libros", font=("Arial", 18, "bold"), bg="#f4f4f4").pack(pady=10)

        # Marco principal
        frame = tk.Frame(root, bg="white", bd=2, relief="groove")
        frame.pack(padx=20, pady=10, fill="both", expand=True)

        # Campos
        labels = ["Título", "Año publicación", "ID Autor", "ID Categoría", "ID Editorial", "Stock"]
        self.vars = [tk.StringVar() for _ in labels]

        for i, label in enumerate(labels):
            tk.Label(frame, text=label + ":", bg="white").grid(row=i, column=0, padx=10, pady=5, sticky="e")
            tk.Entry(frame, textvariable=self.vars[i], width=40).grid(row=i, column=1, pady=5)

        ttk.Button(frame, text="Agregar Libro", command=self.agregar_libro).grid(row=len(labels), column=1, sticky="e", pady=10)

        # Tabla
        self.tabla = ttk.Treeview(frame, columns=("ID", "Título", "Año", "Autor", "Categoría", "Editorial", "Stock"), show="headings")
        self.tabla.grid(row=len(labels)+1, column=0, columnspan=3, pady=10)

        for col in self.tabla["columns"]:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, width=120)

        self.cargar_libros()

    def cargar_libros(self):
        # Verifica si la conexión a la base de datos fue exitosa antes de intentar cargar
        if hasattr(self.db, 'cursor') and self.db.cursor:
            for fila in self.tabla.get_children():
                self.tabla.delete(fila)
            libros = self.db.obtener_libros()
            for libro in libros:
                self.tabla.insert("", "end", values=libro)
        else:
            messagebox.showerror("Error de Conexión", "No se pudo conectar a la base de datos. Verifica la consola.")


    def agregar_libro(self):

        if not (hasattr(self.db, 'cursor') and self.db.cursor):
            messagebox.showerror("Error", "No hay conexión a la base de datos para agregar el libro.")
            return

        datos = [v.get() for v in self.vars]
        if not all(datos[:5]):
            messagebox.showwarning("Campos incompletos", "Todos los campos son obligatorios.")
            return
        try:
            titulo, año, id_autor, id_categoria, id_editorial, stock = datos
            self.db.agregar_libro(titulo, int(año), int(id_autor), int(id_categoria), int(id_editorial), int(stock))
            self.cargar_libros()
            for v in self.vars:
                v.set("")
        except ValueError:
            messagebox.showerror("Error", "Verifica que los campos numéricos sean válidos.")
        except Exception as e:
            messagebox.showerror("Error al agregar libro", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = BibliotecaApp(root)
    root.mainloop()


