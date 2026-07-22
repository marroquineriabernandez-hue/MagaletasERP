import customtkinter as ctk

from controllers.producto_controller import ProductoController
from views.productos.producto_form import ProductoForm
from views.components.table import Table


class ProductosView(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="#F5F5F5"
        )

        self.controller = ProductoController()

        self.pack(fill="both", expand=True)

        # ==========================================
        # TÍTULO
        # ==========================================

        titulo = ctk.CTkLabel(
            self,
            text="PRODUCTOS",
            font=("Segoe UI", 28, "bold")
        )

        titulo.pack(anchor="w", padx=30, pady=(25, 10))

        # ==========================================
        # BARRA SUPERIOR
        # ==========================================

        barra = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        barra.pack(fill="x", padx=30, pady=(0, 20))

        self.buscar = ctk.CTkEntry(
            barra,
            width=300,
            placeholder_text="Buscar referencia o nombre..."
        )

        self.buscar.pack(side="left")

        self.buscar.bind("<KeyRelease>", self.buscar_producto)

        boton_actualizar = ctk.CTkButton(
            barra,
            text="Actualizar",
            width=120,
            command=self.cargar_productos
        )

        boton_actualizar.pack(side="right", padx=5)

        boton_nuevo = ctk.CTkButton(
            barra,
            text="Nuevo Producto",
            width=150,
            command=self.nuevo_producto
        )

        boton_nuevo.pack(side="right", padx=10)

        # ==========================================
        # LISTA
        # ==========================================

        self.lista = ctk.CTkTextbox(
            self,
            font=("Consolas", 14),
            width=900,
            height=500
        )

        self.lista.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=(0, 30)
        )

        self.lista.bind("<Double-Button-1>", self.editar_producto)

        self.cargar_productos()

    # ==========================================

    def nuevo_producto(self):

        ventana = ProductoForm(self)

        self.wait_window(ventana)

        self.cargar_productos()

    # ==========================================

    def buscar_producto(self, event=None):

        texto = self.buscar.get().strip()

        if texto == "":
            productos = self.controller.listar_productos()
        else:
            productos = self.controller.buscar_productos(texto)

        self.mostrar_productos(productos)

    # ==========================================

    def cargar_productos(self):

        productos = self.controller.listar_productos()

        self.mostrar_productos(productos)

    # ==========================================



    # ==========================================

    def editar_producto(self, event=None):

        from tkinter import messagebox

        messagebox.showinfo(
            "Próximo Sprint",
            "La edición de productos será el siguiente paso del ERP."
        )
    def mostrar_productos(self, productos):

        # Guardamos la lista para usarla después
        self.productos = productos

        # Limpiamos la lista
        self.lista.delete("1.0", "end")

        # Si no hay productos
        if not productos:

            self.lista.insert(
                "end",
                "No hay productos registrados."
            )

            return

        # Encabezado
        encabezado = (
            f"{'ID':<6}"
            f"{'REF':<15}"
            f"{'NOMBRE':<35}"
            f"{'CATEGORÍA'}\n"
        )

        self.lista.insert("end", encabezado)
        self.lista.insert("end", "-" * 90 + "\n")

        # Productos
        for producto in productos:

            linea = (
                f"{producto['id']:<6}"
                f"{producto['referencia']:<15}"
                f"{producto['nombre']:<35}"
                f"{producto['categoria']}\n"
            )

            self.lista.insert("end", linea)