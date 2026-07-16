import customtkinter as ctk

from config import theme
from views.productos.productos_view import ProductosView


class Sidebar(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            width=230,
            fg_color=theme.SIDEBAR,
            corner_radius=0
        )

        self.master = master

        self.pack_propagate(False)

        titulo = ctk.CTkLabel(
            self,
            text="MAGALETAS ERP",
            font=theme.TITLE_FONT,
            text_color=theme.PRIMARY
        )

        titulo.pack(pady=(30, 40))

        botones = [
            ("🏠 Dashboard", self.dashboard),
            ("🛒 Pedidos", self.pedidos),
            ("👥 Clientes", self.clientes),
            ("📦 Productos", self.productos),
            ("🏭 Bodega", self.bodega),
            ("🧵 Producción", self.produccion),
            ("🚚 Despachos", self.despachos),
            ("📊 Reportes", self.reportes),
            ("⚙ Configuración", self.configuracion)
        ]

        for texto, comando in botones:

            boton = ctk.CTkButton(

                self,

                text=texto,

                command=comando,

                height=42,

                fg_color="transparent",

                hover_color="#EEEEEE",

                anchor="w",

                text_color=theme.TEXT,

                font=theme.MENU_FONT

            )

            boton.pack(fill="x", padx=15, pady=4)

    # ------------------------
    # FUNCIONES DEL MENÚ
    # ------------------------

    def dashboard(self):
        print("Dashboard")

    def pedidos(self):
        print("Pedidos")

    def clientes(self):
        print("Clientes")

    def productos(self):
        ProductosView(self.master)

    def bodega(self):
        print("Bodega")

    def produccion(self):
        print("Producción")

    def despachos(self):
        print("Despachos")

    def reportes(self):
        print("Reportes")

    def configuracion(self):
        print("Configuración")