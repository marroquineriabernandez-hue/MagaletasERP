"""
=========================================================
CORE DEL SISTEMA
=========================================================
"""

import customtkinter as ctk


class MagaletasERP:

    def __init__(self):

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")

        self.root = ctk.CTk()

        self.root.title("MAGALETAS ERP")

        self.root.geometry("1400x800")

        self.root.minsize(1200, 700)

    def run(self):
        self.root.mainloop()