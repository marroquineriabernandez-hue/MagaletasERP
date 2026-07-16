import customtkinter as ctk
from config import theme


class Header(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            height=70,
            fg_color="white",
            corner_radius=0
        )

        self.pack_propagate(False)

        titulo = ctk.CTkLabel(

            self,

            text="Dashboard",

            font=theme.TITLE_FONT,

            text_color=theme.PRIMARY

        )

        titulo.pack(side="left", padx=25)

        usuario = ctk.CTkLabel(

            self,

            text="Magda",

            font=theme.TEXT_FONT

        )

        usuario.pack(side="right", padx=25)