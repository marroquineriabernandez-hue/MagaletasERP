import customtkinter as ctk


class Table(ctk.CTkScrollableFrame):

    def __init__(self, master, columns):
        super().__init__(master, fg_color="transparent")

        self.columns=[]
        for col in columns:
            if isinstance(col,(tuple,list)):
                self.columns.append((col[0],col[1]))
            else:
                self.columns.append((col,150))

        self.rows=[]
        self.selected=None
        self.double_click_callback=None

        self.header=ctk.CTkFrame(self,fg_color="#E9ECEF",corner_radius=8)
        self.header.pack(fill="x",pady=(0,6))

        for titulo,ancho in self.columns:
            ctk.CTkLabel(self.header,text=titulo,width=ancho,anchor="w",
                         font=("Segoe UI",14,"bold")).pack(side="left",padx=(8,4),pady=8)

    def clear(self):
        for r in self.rows:
            r.destroy()
        self.rows.clear()
        self.selected=None

    def add_row(self,values,data=None):
        color="#FFFFFF" if len(self.rows)%2==0 else "#F7F7F7"
        fila=ctk.CTkFrame(self,fg_color=color,corner_radius=6)
        fila.pack(fill="x",pady=1)
        fila.normal_color=color
        fila.data=data

        for i,v in enumerate(values):
            ancho=self.columns[i][1] if i<len(self.columns) else 150
            lbl=ctk.CTkLabel(fila,text=str(v),width=ancho,anchor="w",
                             font=("Segoe UI",13))
            lbl.pack(side="left",padx=(8,4),pady=7)
            lbl.bind("<Button-1>",lambda e,f=fila:self.select(f))
            lbl.bind("<Double-Button-1>",lambda e,f=fila:self.double_click(f))
            lbl.bind("<Enter>",lambda e,f=fila:self.hover(f,True))
            lbl.bind("<Leave>",lambda e,f=fila:self.hover(f,False))

        fila.bind("<Button-1>",lambda e,f=fila:self.select(f))
        fila.bind("<Double-Button-1>",lambda e,f=fila:self.double_click(f))
        fila.bind("<Enter>",lambda e,f=fila:self.hover(f,True))
        fila.bind("<Leave>",lambda e,f=fila:self.hover(f,False))

        self.rows.append(fila)

    def hover(self,fila,inside):
        if fila==self.selected:
            return
        fila.configure(fg_color="#EEF5FF" if inside else fila.normal_color)

    def select(self,fila):
        if self.selected:
            self.selected.configure(fg_color=self.selected.normal_color)
        fila.configure(fg_color="#CFE8FF")
        self.selected=fila

    def get_selected(self):
        return self.selected.data if self.selected else None

    def set_double_click(self,callback):
        self.double_click_callback=callback

    def double_click(self,fila):
        self.select(fila)
        if self.double_click_callback:
            self.double_click_callback(fila.data)
