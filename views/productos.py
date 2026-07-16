import customtkinter as ctk
from tkinter import messagebox

from controllers.producto_controller import ProductoController


class ProductosView(ctk.CTkToplevel):

    def __init__(self, master):

        super().__init__(master)

        # Mantener la ventana delante del Dashboard
        self.transient(master)
        self.grab_set()
        self.focus_force()
        self.lift()

        self.controller = ProductoController()

        self.title("Nuevo Producto")
        self.geometry("600x500")
        self.resizable(False, False)

        # -----------------------
        # REFERENCIA
        # -----------------------

        ctk.CTkLabel(
            self,
            text="Referencia"
        ).pack(pady=(20, 5))

        self.txt_referencia = ctk.CTkEntry(
            self,
            width=300
        )

        self.txt_referencia.pack()

        # -----------------------
        # NOMBRE
        # -----------------------

        ctk.CTkLabel(
            self,
            text="Nombre"
        ).pack(pady=(15, 5))

        self.txt_nombre = ctk.CTkEntry(
            self,
            width=300
        )

        self.txt_nombre.pack()

        # -----------------------
        # CATEGORÍA
        # -----------------------

        ctk.CTkLabel(
            self,
            text="Categoría (ID)"
        ).pack(pady=(15, 5))

        self.txt_categoria = ctk.CTkEntry(
            self,
            width=300
        )

        self.txt_categoria.pack()

        # -----------------------
        # DESCRIPCIÓN
        # -----------------------

        ctk.CTkLabel(
            self,
            text="Descripción"
        ).pack(pady=(15, 5))

        self.txt_descripcion = ctk.CTkTextbox(
            self,
            width=300,
            height=100
        )

        self.txt_descripcion.pack()

        # -----------------------
        # BOTÓN
        # -----------------------

        ctk.CTkButton(

            self,

            text="Guardar Producto",

            command=self.guardar

        ).pack(pady=25)

    def guardar(self):

        try:

            categoria = int(self.txt_categoria.get())

        except ValueError:

            messagebox.showerror(
                "Error",
                "La categoría debe ser un número."
            )

            return

        ok = self.controller.guardar(

            self.txt_referencia.get(),

            self.txt_nombre.get(),

            categoria,

            self.txt_descripcion.get("1.0", "end").strip(),

            ""

        )

        if ok:

            messagebox.showinfo(
                "Correcto",
                "Producto guardado correctamente."
            )

            self.destroy()

        else:

            messagebox.showerror(
                "Error",
                "No fue posible guardar el producto."
            )