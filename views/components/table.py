import customtkinter as ctk


class Table(ctk.CTkScrollableFrame):

    def __init__(self, master, columns):

        super().__init__(master)

        self.columns = columns
        self.rows = []
        self.selected = None

        self.header = ctk.CTkFrame(self)
        self.header.pack(fill="x", pady=(0, 5))

        for col in columns:

            lbl = ctk.CTkLabel(
                self.header,
                text=col,
                font=("Segoe UI", 14, "bold"),
                anchor="w"
            )

            lbl.pack(side="left", padx=10, expand=True)

    def clear(self):

        for row in self.rows:
            row.destroy()

        self.rows.clear()
        self.selected = None

    def add_row(self, values, data=None):

        fila = ctk.CTkFrame(self, corner_radius=8)

        fila.pack(fill="x", pady=2)

        fila.data = data

        for valor in values:

            lbl = ctk.CTkLabel(
                fila,
                text=str(valor),
                anchor="w"
            )

            lbl.pack(
                side="left",
                padx=10,
                pady=8,
                expand=True
            )

        fila.bind("<Button-1>", lambda e, f=fila: self.select(f))

        for widget in fila.winfo_children():
            widget.bind("<Button-1>", lambda e, f=fila: self.select(f))

        self.rows.append(fila)

    def select(self, fila):

        if self.selected:

            self.selected.configure(fg_color="transparent")

        fila.configure(fg_color="#D6EAF8")

        self.selected = fila

    def get_selected(self):

        if self.selected:

            return self.selected.data

        return None