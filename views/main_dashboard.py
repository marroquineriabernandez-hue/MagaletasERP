import customtkinter as ctk

from views.sidebar import Sidebar
from views.header import Header
from views.content import Content

from config import theme


class Dashboard:

    def __init__(self, root):

        root.configure(fg_color=theme.BACKGROUND)

        # ------------------------
        # Menú izquierdo
        # ------------------------

        self.sidebar = Sidebar(root)

        self.sidebar.pack(side="left", fill="y")

        # ------------------------
        # Panel derecho
        # ------------------------

        self.panel = ctk.CTkFrame(
            root,
            fg_color=theme.BACKGROUND
        )

        self.panel.pack(fill="both", expand=True)

        # ------------------------
        # Header
        # ------------------------

        self.header = Header(self.panel)

        self.header.pack(fill="x")

        # ------------------------
        # Contenido
        # ------------------------

        self.content = Content(self.panel)

        self.content.pack(fill="both", expand=True)