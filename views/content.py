import customtkinter as ctk

from views.components.stat_card import StatCard


class Content(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="#F5F5F5"
        )

        self.pack(fill="both", expand=True)

        titulo = ctk.CTkLabel(
            self,
            text="Centro de Operaciones",
            font=("Segoe UI", 28, "bold")
        )

        titulo.pack(anchor="w", padx=30, pady=30)

        fila = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        fila.pack(fill="x", padx=25)

        datos = [

            ("Pedidos Hoy",0,"#8A004F"),

            ("Bodega",0,"#1976D2"),

            ("Producción",0,"#2E7D32"),

            ("Despachos",0,"#FB8C00")

        ]

        for titulo,valor,color in datos:

            card = StatCard(

                fila,

                titulo,

                valor,

                color

            )

            card.pack(side="left", padx=15)