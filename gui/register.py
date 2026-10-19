import customtkinter as ctk
from database.database import Database


class RegisterWindow(ctk.CTk):

    def __init__(self, login_window=None):
        super().__init__()

        self.login_window = login_window

        self.title("Advanced Port Scanner - Register")
        self.geometry("500x600")
        self.resizable(False, False)

        self.db = Database()

        self.create_ui()

    def create_ui(self):

        title = ctk.CTkLabel(
            self,
            text="Create Account",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title.pack(pady=(40, 30))

        self.name_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Name"
        )
        self.name_entry.pack(pady=10)

        self.emp_id_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Employee ID"
        )
        self.emp_id_entry.pack(pady=10)

        self.email_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Email"
        )
        self.email_entry.pack(pady=10)

        self.password_entry = ctk.CTkEntry(
            self,
            width=300,
            height=40,
            placeholder_text="Password",
            show="*"
        )
        self.password_entry.pack(pady=10)

        self.register_button = ctk.CTkButton(
            self,
            text="Register",
            width=300,
            height=40,
            command=self.register
        )
        self.register_button.pack(pady=(25, 10))

        self.back_button = ctk.CTkButton(
            self,
            text="Back to Login",
            width=300,
            height=40,
            fg_color="transparent",
            border_width=1,
            command=self.back_to_login
        )
        self.back_button.pack(pady=10)

        self.message_label = ctk.CTkLabel(
            self,
            text=""
        )
        self.message_label.pack(pady=15)

    def register(self):

        name = self.name_entry.get().strip()
        emp_id = self.emp_id_entry.get().strip()
        email = self.email_entry.get().strip()
        password = self.password_entry.get()

        if not name or not emp_id or not email or not password:

            self.message_label.configure(
                text="Please fill all fields."
            )
            return

        success, message = self.db.register_user(
            name,
            emp_id,
            email,
            password
        )

        self.message_label.configure(
            text=message
        )

        if success:

            self.after(
                1000,
                self.back_to_login
            )

    def back_to_login(self):

        self.destroy()

        if self.login_window:
            self.login_window.deiconify()


if __name__ == "__main__":

    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    app = RegisterWindow()
    app.mainloop()