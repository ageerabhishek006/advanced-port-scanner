import customtkinter as ctk
import threading
import os
from tkinter import messagebox

from scanner.port_scanner import PortScanner
from scanner.os_detector import OSDetector
from database.database import Database
from reports.pdf_report import PDFReport
from reports.email_report import EmailReport
from gui.about import AboutWindow


class PortScannerApp(ctk.CTk):

    def __init__(self, user):
        super().__init__()

        # Logged-in user
        self.current_user = user

        # Window settings
        self.title("Advanced Port Scanner")
        self.geometry("1100x700")
        self.minsize(950, 600)

        # Application icon
        icon_path = os.path.join(
            os.path.dirname(__file__),
            "assets",
            "scanner.ico"
        )

        if os.path.exists(icon_path):
            try:
                self.iconbitmap(icon_path)
            except Exception:
                pass

        # Scanner variables
        self.scanner = None
        self.scan_thread = None

        self.last_results = []
        self.last_pdf_path = None

        # Initialize modules
        self.db = Database()
        self.os_detector = OSDetector()
        self.pdf_report = PDFReport()
        self.email_report = EmailReport()

        # Create GUI
        self.create_ui()

    # =========================================================
    # GUI
    # =========================================================

    def create_ui(self):

        # -----------------------------------------------------
        # HEADER
        # -----------------------------------------------------

        header_frame = ctk.CTkFrame(self)
        header_frame.pack(
            fill="x",
            padx=15,
            pady=15
        )

        title_label = ctk.CTkLabel(
            header_frame,
            text="Advanced Port Scanner",
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            )
        )

        title_label.grid(
            row=0,
            column=0,
            columnspan=7,
            pady=(15, 5)
        )

        user_label = ctk.CTkLabel(
            header_frame,
            text=f"Logged in as: {self.current_user[1]}",
            font=ctk.CTkFont(size=13)
        )

        user_label.grid(
            row=1,
            column=0,
            columnspan=7,
            pady=(0, 10)
        )

        # Scan History
        self.history_button = ctk.CTkButton(
            header_frame,
            text="Scan History",
            width=110,
            command=self.show_history
        )

        self.history_button.grid(
            row=2,
            column=1,
            padx=5,
            pady=(5, 15)
        )

        # Export PDF
        self.export_button = ctk.CTkButton(
            header_frame,
            text="Export PDF",
            width=100,
            command=self.export_pdf,
            state="disabled"
        )

        self.export_button.grid(
            row=2,
            column=2,
            padx=5,
            pady=(5, 15)
        )

        # Email Report
        self.email_button = ctk.CTkButton(
            header_frame,
            text="Email Report",
            width=110,
            command=self.email_report_dialog,
            state="disabled"
        )

        self.email_button.grid(
            row=2,
            column=3,
            padx=5,
            pady=(5, 15)
        )

        # About
        self.about_button = ctk.CTkButton(
            header_frame,
            text="About",
            width=90,
            command=self.show_about
        )

        self.about_button.grid(
            row=2,
            column=5,
            padx=5,
            pady=(5, 15)
        )

        # Logout
        self.logout_button = ctk.CTkButton(
            header_frame,
            text="Logout",
            width=90,
            fg_color="red",
            hover_color="darkred",
            command=self.logout
        )

        self.logout_button.grid(
            row=2,
            column=6,
            padx=5,
            pady=(5, 15)
        )

        header_frame.grid_columnconfigure(
            0,
            weight=1
        )

        header_frame.grid_columnconfigure(
            4,
            weight=1
        )

        # -----------------------------------------------------
        # SCAN CONFIGURATION
        # -----------------------------------------------------

        input_frame = ctk.CTkFrame(self)

        input_frame.pack(
            fill="x",
            padx=15,
            pady=10
        )

        input_title = ctk.CTkLabel(
            input_frame,
            text="Scan Configuration",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        input_title.grid(
            row=0,
            column=0,
            columnspan=6,
            pady=(20, 15)
        )

        # Target
        target_label = ctk.CTkLabel(
            input_frame,
            text="Target:"
        )

        target_label.grid(
            row=1,
            column=0,
            padx=10,
            pady=10
        )

        self.target_entry = ctk.CTkEntry(
            input_frame,
            width=250,
            placeholder_text="127.0.0.1 or hostname"
        )

        self.target_entry.grid(
            row=1,
            column=1,
            padx=10,
            pady=10
        )

        # Start Port
        start_label = ctk.CTkLabel(
            input_frame,
            text="Start Port:"
        )

        start_label.grid(
            row=1,
            column=2,
            padx=10,
            pady=10
        )

        self.start_port_entry = ctk.CTkEntry(
            input_frame,
            width=120,
            placeholder_text="1"
        )

        self.start_port_entry.grid(
            row=1,
            column=3,
            padx=10,
            pady=10
        )

        # End Port
        end_label = ctk.CTkLabel(
            input_frame,
            text="End Port:"
        )

        end_label.grid(
            row=1,
            column=4,
            padx=10,
            pady=10
        )

        self.end_port_entry = ctk.CTkEntry(
            input_frame,
            width=120,
            placeholder_text="1024"
        )

        self.end_port_entry.grid(
            row=1,
            column=5,
            padx=10,
            pady=10
        )

        # Start Scan
        self.start_button = ctk.CTkButton(
            input_frame,
            text="Start Scan",
            width=150,
            height=40,
            command=self.start_scan
        )

        self.start_button.grid(
            row=2,
            column=2,
            padx=10,
            pady=(15, 20)
        )

        # Stop Scan
        self.stop_button = ctk.CTkButton(
            input_frame,
            text="Stop Scan",
            width=150,
            height=40,
            fg_color="red",
            hover_color="darkred",
            command=self.stop_scan,
            state="disabled"
        )

        self.stop_button.grid(
            row=2,
            column=3,
            padx=10,
            pady=(15, 20)
        )

        # -----------------------------------------------------
        # STATUS
        # -----------------------------------------------------

        self.status_label = ctk.CTkLabel(
            self,
            text="Ready to scan",
            font=ctk.CTkFont(size=14)
        )

        self.status_label.pack(
            pady=5
        )

        # -----------------------------------------------------
        # RESULTS
        # -----------------------------------------------------

        results_frame = ctk.CTkFrame(self)

        results_frame.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        results_title = ctk.CTkLabel(
            results_frame,
            text="Scan Results",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        results_title.pack(
            pady=(15, 10)
        )

        self.results_text = ctk.CTkTextbox(
            results_frame,
            font=ctk.CTkFont(
                family="Consolas",
                size=13
            )
        )

        self.results_text.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=(0, 15)
        )

    # =========================================================
    # START SCAN
    # =========================================================

    def start_scan(self):

        target = self.target_entry.get().strip()

        start_port_text = (
            self.start_port_entry.get().strip()
        )

        end_port_text = (
            self.end_port_entry.get().strip()
        )

        # Check target
        if not target:

            messagebox.showerror(
                "Invalid Input",
                "Please enter a target."
            )

            return

        # Check ports
        try:

            start_port = int(
                start_port_text
            )

            end_port = int(
                end_port_text
            )

        except ValueError:

            messagebox.showerror(
                "Invalid Port",
                "Ports must be valid numbers."
            )

            return

        # Port range validation
        if start_port < 1 or start_port > 65535:

            messagebox.showerror(
                "Invalid Port",
                "Start port must be between 1 and 65535."
            )

            return

        if end_port < 1 or end_port > 65535:

            messagebox.showerror(
                "Invalid Port",
                "End port must be between 1 and 65535."
            )

            return

        if start_port > end_port:

            messagebox.showerror(
                "Invalid Range",
                "Start port cannot be greater than end port."
            )

            return

        # Maximum range
        if end_port - start_port + 1 > 10000:

            messagebox.showerror(
                "Port Range Too Large",
                "Please scan a maximum of 10,000 ports at a time."
            )

            return

        # Clear previous results
        self.results_text.delete(
            "1.0",
            "end"
        )

        self.last_results = []
        self.last_pdf_path = None

        # Disable buttons
        self.export_button.configure(
            state="disabled"
        )

        self.email_button.configure(
            state="disabled"
        )

        self.start_button.configure(
            state="disabled"
        )

        self.stop_button.configure(
            state="normal"
        )

        self.status_label.configure(
            text="Scanning..."
        )

        # Create scanner
        self.scanner = PortScanner(
            target,
            start_port,
            end_port,
            max_workers=100
        )

        # Run scanner in background
        self.scan_thread = threading.Thread(
            target=self.run_scan,
            daemon=True
        )

        self.scan_thread.start()

    # =========================================================
    # RUN SCAN
    # =========================================================

    def run_scan(self):

        try:

            results = self.scanner.scan()

            self.after(
                0,
                lambda: self.scan_completed(results)
            )

        except Exception as error:

            self.after(
                0,
                lambda: self.scan_error(str(error))
            )

    # =========================================================
    # SCAN COMPLETED
    # =========================================================

    def scan_completed(self, results):

        self.last_results = results

        self.results_text.delete(
            "1.0",
            "end"
        )

        if results:

            header = (
                f"{'PORT':<8}"
                f"{'STATE':<10}"
                f"{'SERVICE':<18}"
                f"BANNER\n"
            )

            self.results_text.insert(
                "end",
                header
            )

            self.results_text.insert(
                "end",
                "-" * 100 + "\n"
            )

            for result in results:

                port = result.get(
                    "port",
                    ""
                )

                state = result.get(
                    "state",
                    ""
                )

                service = result.get(
                    "service",
                    "Unknown"
                )

                banner = result.get(
                    "banner",
                    "No banner"
                )

                banner = str(
                    banner
                ).replace(
                    "\n",
                    " "
                ).replace(
                    "\r",
                    " "
                )

                line = (
                    f"{port:<8}"
                    f"{state:<10}"
                    f"{service:<18}"
                    f"{banner}\n"
                )

                self.results_text.insert(
                    "end",
                    line
                )

        else:

            self.results_text.insert(
                "end",
                "No open ports were found.\n"
            )

        # Update status
        self.status_label.configure(
            text=(
                f"SCAN COMPLETED - "
                f"{len(results)} open port(s) found"
            )
        )

        # Enable buttons
        self.start_button.configure(
            state="normal"
        )

        self.stop_button.configure(
            state="disabled"
        )

        self.export_button.configure(
            state="normal"
        )

        self.email_button.configure(
            state="normal"
        )

        # Save scan history
        try:

            target = (
                self.target_entry.get().strip()
            )

            start_port = int(
                self.start_port_entry.get()
            )

            end_port = int(
                self.end_port_entry.get()
            )

            self.db.save_scan(
                self.current_user[0],
                target,
                start_port,
                end_port,
                len(results)
            )

        except Exception as error:

            print(
                "History save error:",
                error
            )

    # =========================================================
    # SCAN ERROR
    # =========================================================

    def scan_error(self, error):

        self.status_label.configure(
            text="SCAN ERROR"
        )

        self.results_text.delete(
            "1.0",
            "end"
        )

        self.results_text.insert(
            "end",
            f"Error: {error}"
        )

        self.start_button.configure(
            state="normal"
        )

        self.stop_button.configure(
            state="disabled"
        )

        self.export_button.configure(
            state="disabled"
        )

        self.email_button.configure(
            state="disabled"
        )

    # =========================================================
    # STOP SCAN
    # =========================================================

    def stop_scan(self):

        if self.scanner:

            self.scanner.stop()

            self.status_label.configure(
                text="Stopping scan..."
            )

            self.stop_button.configure(
                state="disabled"
            )

    # =========================================================
    # EXPORT PDF
    # =========================================================

    def export_pdf(self):

        if not self.last_results:

            messagebox.showwarning(
                "No Results",
                "Please complete a scan first."
            )

            return

        try:

            target = (
                self.target_entry.get().strip()
            )

            start_port = int(
                self.start_port_entry.get()
            )

            end_port = int(
                self.end_port_entry.get()
            )

            user_info = {

                "name":
                    self.current_user[1],

                "emp_id":
                    self.current_user[2],

                "email":
                    self.current_user[3]
            }

            pdf_path = (
                self.pdf_report.generate_report(
                    target=target,
                    start_port=start_port,
                    end_port=end_port,
                    results=self.last_results,
                    user_info=user_info
                )
            )

            self.last_pdf_path = pdf_path

            messagebox.showinfo(
                "PDF Report",
                "PDF report generated successfully.\n\n"
                f"{pdf_path}"
            )

        except Exception as error:

            messagebox.showerror(
                "PDF Error",
                str(error)
            )

    # =========================================================
    # EMAIL REPORT
    # =========================================================

    def email_report_dialog(self):

        if not self.last_results:

            messagebox.showwarning(
                "No Results",
                "Please complete a scan first."
            )

            return

        dialog = ctk.CTkToplevel(
            self
        )

        dialog.title(
            "Email Scan Report"
        )

        dialog.geometry(
            "500x350"
        )

        dialog.resizable(
            False,
            False
        )

        dialog.transient(
            self
        )

        # Title
        title = ctk.CTkLabel(
            dialog,
            text="Email Scan Report",
            font=ctk.CTkFont(
                size=24,
                weight="bold"
            )
        )

        title.pack(
            pady=(30, 20)
        )

        info = ctk.CTkLabel(
            dialog,
            text="Enter the recipient email address:"
        )

        info.pack(
            pady=5
        )

        email_entry = ctk.CTkEntry(
            dialog,
            width=350,
            height=40,
            placeholder_text="recipient@example.com"
        )

        email_entry.pack(
            pady=15
        )

        status = ctk.CTkLabel(
            dialog,
            text=""
        )

        status.pack(
            pady=10
        )

        def send_email():

            recipient = (
                email_entry.get().strip()
            )

            if not recipient:

                status.configure(
                    text="Please enter an email address."
                )

                return

            send_button.configure(
                state="disabled"
            )

            status.configure(
                text="Generating PDF and sending email..."
            )

            try:

                target = (
                    self.target_entry.get().strip()
                )

                start_port = int(
                    self.start_port_entry.get()
                )

                end_port = int(
                    self.end_port_entry.get()
                )

                user_info = {

                    "name":
                        self.current_user[1],

                    "emp_id":
                        self.current_user[2],

                    "email":
                        self.current_user[3]
                }

                # Generate PDF
                pdf_path = (
                    self.pdf_report.generate_report(
                        target=target,
                        start_port=start_port,
                        end_port=end_port,
                        results=self.last_results,
                        user_info=user_info
                    )
                )

                self.last_pdf_path = pdf_path

                # Send email
                success, message = (
                    self.email_report.send_report(
                        recipient,
                        pdf_path,
                        target
                    )
                )

                if success:

                    status.configure(
                        text="Email sent successfully."
                    )

                    messagebox.showinfo(
                        "Email Report",
                        "The scan report was sent successfully."
                    )

                    dialog.destroy()

                else:

                    status.configure(
                        text=message
                    )

                    send_button.configure(
                        state="normal"
                    )

            except Exception as error:

                status.configure(
                    text=f"Error: {error}"
                )

                send_button.configure(
                    state="normal"
                )

        # Send
        send_button = ctk.CTkButton(
            dialog,
            text="Send Report",
            width=200,
            height=40,
            command=send_email
        )

        send_button.pack(
            pady=15
        )

        # Cancel
        close_button = ctk.CTkButton(
            dialog,
            text="Cancel",
            width=200,
            height=40,
            fg_color="transparent",
            border_width=1,
            command=dialog.destroy
        )

        close_button.pack(
            pady=5
        )

    # =========================================================
    # SCAN HISTORY
    # =========================================================

    def show_history(self):

        history_window = ctk.CTkToplevel(
            self
        )

        history_window.title(
            "Scan History"
        )

        history_window.geometry(
            "900x600"
        )

        history_window.transient(
            self
        )

        title = ctk.CTkLabel(
            history_window,
            text="Scan History",
            font=ctk.CTkFont(
                size=25,
                weight="bold"
            )
        )

        title.pack(
            pady=(25, 15)
        )

        history_text = ctk.CTkTextbox(
            history_window,
            font=ctk.CTkFont(
                family="Consolas",
                size=13
            )
        )

        history_text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        history = (
            self.db.get_scan_history(
                self.current_user[0]
            )
        )

        if not history:

            history_text.insert(
                "end",
                "No scan history available."
            )

        else:

            header = (
                f"{'ID':<6}"
                f"{'TARGET':<22}"
                f"{'START':<10}"
                f"{'END':<10}"
                f"{'OPEN':<8}"
                f"DATE/TIME\n"
            )

            history_text.insert(
                "end",
                header
            )

            history_text.insert(
                "end",
                "-" * 100 + "\n"
            )

            for row in history:

                scan_id = row[0]
                target = row[1]
                start_port = row[2]
                end_port = row[3]
                open_ports = row[4]
                scan_time = row[5]

                line = (
                    f"{scan_id:<6}"
                    f"{target:<22}"
                    f"{start_port:<10}"
                    f"{end_port:<10}"
                    f"{open_ports:<8}"
                    f"{scan_time}\n"
                )

                history_text.insert(
                    "end",
                    line
                )

        close_button = ctk.CTkButton(
            history_window,
            text="Close",
            width=150,
            command=history_window.destroy
        )

        close_button.pack(
            pady=(0, 20)
        )

    # =========================================================
    # ABOUT
    # =========================================================

    def show_about(self):

        about_window = AboutWindow(
            self,
            self.current_user
        )

        about_window.focus()

    # =========================================================
    # LOGOUT
    # =========================================================

    def logout(self):

        result = messagebox.askyesno(
            "Logout",
            "Are you sure you want to logout?"
        )

        if not result:
            return

        self.db.close()

        self.destroy()

        from gui.login import LoginWindow

        login_window = LoginWindow()

        login_window.mainloop()


# =============================================================
# PROGRAM START
# =============================================================

if __name__ == "__main__":

    ctk.set_appearance_mode(
        "dark"
    )

    ctk.set_default_color_theme(
        "blue"
    )

    from gui.login import LoginWindow

    login_window = LoginWindow()

    login_window.mainloop()