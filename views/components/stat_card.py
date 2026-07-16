import customtkinter as ctk
from config import theme


class StatCard(ctk.CTkFrame):

    def __init__(self, master, titulo, valor, color):

        super().__init__(
            master,
            fg_color=theme.CARD,
            corner_radius=15,
            border_width=1,
            border_color="#E5E5E5",
            width=240,
            height=130
        )

        self.pack_propagate(False)

        titulo_lbl = ctk.CTkLabel(
            self,
            text=titulo,
            font=("Segoe UI", 15, "bold"),
            text_color="#666666"
        )

        titulo_lbl.pack(anchor="w", padx=20, pady=(15, 0))

        valor_lbl = ctk.CTkLabel(
            self,
            text=str(valor),
            font=("Segoe UI", 38, "bold"),
            text_color=color
        )

        valor_lbl.pack(anchor="center", pady=15)