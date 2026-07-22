import customtkinter as ctk

from views.dashboard.dashboard_view import DashboardView


class Content(ctk.CTkFrame):

    def __init__(self, master):

        super().__init__(
            master,
            fg_color="#F5F5F5"
        )

        self.current_view = None

        self.pack(fill="both", expand=True)

        self.show(DashboardView)

    def show(self, view_class):

        if self.current_view is not None:
            self.current_view.destroy()

        self.current_view = view_class(self)
        self.current_view.pack(fill="both", expand=True)