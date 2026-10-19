import customtkinter as ctk

from database.database import Database


class LoginWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title(
            "Advanced Port Scanner - Login"
        )

        self.geometry(
            "500x500"
        )

        self.resizable(
            False,
            False
        )

        self.db = Database()

        self.create_ui()

    # ========================================================
    # CREATE LOGIN UI
    # ========================================================

    def create_ui(self):

        title = ctk.CTkLabel(
            self,
            text="Advanced Port Scanner",
            font=ctk.CTkFont(
                size=28,
                weight="bold"
            )
        )

        title.pack(
            pady=(50, 10)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Login to continue",
            font=ctk.CTkFont(
                size=15
            )
        )

        subtitle.pack(
            pady=(0, 30)
        )

        # ----------------------------------------------------
        # Employee ID
        # ----------------------------------------------------

        self.emp_id_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Employee ID"
        )

        self.emp_id_entry.pack(
            pady=10
        )

        # ----------------------------------------------------
        # Password
        # ----------------------------------------------------

        self.password_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Password",
            show="*"
        )

        self.password_entry.pack(
            pady=10
        )

        # ----------------------------------------------------
        # Login Button
        # ----------------------------------------------------

        self.login_button = ctk.CTkButton(
            self,
            text="Login",
            width=300,
            height=40,
            command=self.login
        )

        self.login_button.pack(
            pady=(20, 10)
        )

        # ----------------------------------------------------
        # Register Button
        # ----------------------------------------------------

        self.register_button = ctk.CTkButton(
            self,
            text="Create Account",
            width=300,
            height=40,
            fg_color="transparent",
            border_width=1,
            command=self.open_register
        )

        self.register_button.pack(
            pady=10
        )

        # ----------------------------------------------------
        # Message
        # ----------------------------------------------------

        self.message_label = ctk.CTkLabel(
            self,
            text=""
        )

        self.message_label.pack(
            pady=15
        )

        # ----------------------------------------------------
        # Enter key = Login
        # ----------------------------------------------------

        self.bind(
            "<Return>",
            lambda event: self.login()
        )

    # ========================================================
    # LOGIN
    # ========================================================

    def login(self):

        emp_id = (
            self.emp_id_entry
            .get()
            .strip()
        )

        password = (
            self.password_entry
            .get()
        )

        # ----------------------------------------------------
        # Validate fields
        # ----------------------------------------------------

        if not emp_id or not password:

            self.message_label.configure(
                text="Please enter Employee ID and password."
            )

            return

        # ----------------------------------------------------
        # Check database
        # ----------------------------------------------------

        success, user = (
            self.db.login_user(
                emp_id,
                password
            )
        )

        # ----------------------------------------------------
        # Successful login
        # ----------------------------------------------------

        if success:

            self.message_label.configure(
                text=f"Welcome, {user[1]}!"
            )

            self.login_button.configure(
                state="disabled"
            )

            self.register_button.configure(
                state="disabled"
            )

            self.after(
                500,
                lambda: self.open_dashboard(user)
            )

        # ----------------------------------------------------
        # Failed login
        # ----------------------------------------------------

        else:

            self.message_label.configure(
                text="Invalid Employee ID or password."
            )

    # ========================================================
    # OPEN REGISTER
    # ========================================================

    def open_register(self):

        from gui.register import RegisterWindow

        register_window = RegisterWindow(
            self
        )

        self.withdraw()

        register_window.mainloop()

    # ========================================================
    # OPEN DASHBOARD
    # ========================================================

    def open_dashboard(self, user):

        self.db.close()

        self.destroy()

        from main import PortScannerApp

        app = PortScannerApp(
            user
        )

        app.mainloop()


# ============================================================
# RUN LOGIN WINDOW DIRECTLY
# ============================================================

if __name__ == "__main__":

    ctk.set_appearance_mode(
        "dark"
    )

    ctk.set_default_color_theme(
        "blue"
    )

    app = LoginWindow()

    app.mainloop()