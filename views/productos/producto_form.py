import customtkinter as ctk
from tkinter import filedialog, messagebox
from controllers.producto_controller import ProductoController
from PIL import Image

class ProductoForm(ctk.CTkToplevel):

    def __init__(self, master):
        super().__init__(master)

        self.controller = ProductoController()

        self.title("Nuevo Producto")
        self.geometry("850x620")
        self.resizable(False, False)

        self.transient(master)
        self.grab_set()
        self.focus_force()
        self.lift()
        self.bind("<Escape>", lambda e: self.destroy())

        self.foto = ""

        titulo = ctk.CTkLabel(self, text="NUEVO PRODUCTO", font=("Segoe UI", 26, "bold"))
        titulo.pack(pady=20)

        cuerpo = ctk.CTkFrame(self, fg_color="transparent")
        cuerpo.pack(fill="both", expand=True, padx=25, pady=10)

        izquierda = ctk.CTkFrame(cuerpo, fg_color="transparent")
        izquierda.pack(side="left", fill="both", expand=True)

        derecha = ctk.CTkFrame(cuerpo, fg_color="transparent")
        derecha.pack(side="right", padx=20)

        ctk.CTkLabel(izquierda, text="Referencia").pack(anchor="w")
        self.txt_referencia = ctk.CTkEntry(izquierda, width=350)
        self.txt_referencia.pack(pady=(0,15))

        ctk.CTkLabel(izquierda, text="Nombre").pack(anchor="w")
        self.txt_nombre = ctk.CTkEntry(izquierda, width=350)
        self.txt_nombre.pack(pady=(0,15))

        ctk.CTkLabel(izquierda, text="Categoría").pack(anchor="w")
        categorias = self.controller.listar_categorias()
        self.ids_categoria = {}
        nombres = []
        for categoria in categorias:
            nombres.append(categoria["nombre"])
            self.ids_categoria[categoria["nombre"]] = categoria["id"]

        self.cmb_categoria = ctk.CTkComboBox(izquierda, values=nombres, width=350)
        self.cmb_categoria.pack(pady=(0,15))
        if nombres:
            self.cmb_categoria.set(nombres[0])

        ctk.CTkLabel(izquierda, text="Descripción").pack(anchor="w")
        self.txt_descripcion = ctk.CTkTextbox(izquierda, width=350, height=170)
        self.txt_descripcion.pack()

        self.lbl_foto = ctk.CTkLabel(derecha, text="Sin imagen", width=250, height=250, fg_color="#EFEFEF", corner_radius=10)
        self.lbl_foto.pack()

        ctk.CTkButton(derecha, text="Seleccionar Imagen", width=220, command=self.seleccionar_imagen).pack(pady=20)

        botones = ctk.CTkFrame(self, fg_color="transparent")
        botones.pack(pady=15)

        ctk.CTkButton(botones, text="Guardar", width=150, command=self.guardar).pack(side="left", padx=10)
        ctk.CTkButton(botones, text="Cancelar", width=150, fg_color="#999999", command=self.destroy).pack(side="left", padx=10)

    def seleccionar_imagen(self):
        archivo = filedialog.askopenfilename(filetypes=[("Imágenes","*.png *.jpg *.jpeg")])
        if archivo:
            self.foto = archivo
            try:
                img = ctk.CTkImage(light_image=Image.open(archivo), size=(250,250))
                self.lbl_foto.configure(image=img, text="")
                self.lbl_foto.image = img
            except Exception:
                self.lbl_foto.configure(text="Imagen seleccionada")

    def guardar(self):
        categoria = self.ids_categoria[self.cmb_categoria.get()]
        ok, mensaje = self.controller.guardar(
            self.txt_referencia.get(),
            self.txt_nombre.get(),
            categoria,
            self.txt_descripcion.get("1.0","end").strip(),
            self.foto
        )

        if ok:
            messagebox.showinfo("Correcto", mensaje)
            self.destroy()
        else:
            messagebox.showerror("Error", mensaje)
