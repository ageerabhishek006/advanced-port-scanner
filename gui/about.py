import customtkinter as ctk


class AboutWindow(ctk.CTkToplevel):

    def __init__(self, parent, user):

        super().__init__(parent)

        self.user = user

        self.title("About - Advanced Port Scanner")
        self.geometry("650x650")
        self.minsize(600, 600)

        self.transient(parent)

        self.create_ui()

    def create_ui(self):

        # =====================================================
        # TITLE
        # =====================================================

        title = ctk.CTkLabel(
            self,
            text="Advanced Port Scanner",
            font=ctk.CTkFont(
                size=30,
                weight="bold"
            )
        )

        title.pack(
            pady=(30, 5)
        )

        subtitle = ctk.CTkLabel(
            self,
            text="Cybersecurity Network Scanning Tool",
            font=ctk.CTkFont(
                size=15
            )
        )

        subtitle.pack(
            pady=(0, 25)
        )

        # =====================================================
        # PROJECT INFORMATION
        # =====================================================

        project_frame = ctk.CTkFrame(self)

        project_frame.pack(
            fill="x",
            padx=40,
            pady=10
        )

        project_title = ctk.CTkLabel(
            project_frame,
            text="Project Information",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        project_title.pack(
            pady=(20, 15)
        )

        project_info = (
            "Advanced Port Scanner is a Python-based "
            "cybersecurity tool designed for authorized "
            "network security testing.\n\n"
            "The application performs TCP port scanning, "
            "service detection, banner grabbing and "
            "local system information detection."
        )

        project_label = ctk.CTkLabel(
            project_frame,
            text=project_info,
            justify="left",
            wraplength=520,
            font=ctk.CTkFont(
                size=13
            )
        )

        project_label.pack(
            padx=25,
            pady=(0, 20)
        )

        # =====================================================
        # TEAM INFORMATION
        # =====================================================

        team_frame = ctk.CTkFrame(self)

        team_frame.pack(
            fill="x",
            padx=40,
            pady=10
        )

        team_title = ctk.CTkLabel(
            team_frame,
            text="Team / User Information",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        team_title.pack(
            pady=(20, 15)
        )

        name = self.user[1]
        emp_id = self.user[2]
        email = self.user[3]

        name_label = ctk.CTkLabel(
            team_frame,
            text=f"Name       : {name}",
            font=ctk.CTkFont(
                size=14
            )
        )

        name_label.pack(
            anchor="w",
            padx=40,
            pady=5
        )

        emp_label = ctk.CTkLabel(
            team_frame,
            text=f"Employee ID: {emp_id}",
            font=ctk.CTkFont(
                size=14
            )
        )

        emp_label.pack(
            anchor="w",
            padx=40,
            pady=5
        )

        email_label = ctk.CTkLabel(
            team_frame,
            text=f"Email      : {email}",
            font=ctk.CTkFont(
                size=14
            )
        )

        email_label.pack(
            anchor="w",
            padx=40,
            pady=(5, 20)
        )

        # =====================================================
        # FEATURES
        # =====================================================

        features_frame = ctk.CTkFrame(self)

        features_frame.pack(
            fill="x",
            padx=40,
            pady=10
        )

        features_title = ctk.CTkLabel(
            features_frame,
            text="Key Features",
            font=ctk.CTkFont(
                size=20,
                weight="bold"
            )
        )

        features_title.pack(
            pady=(20, 10)
        )

        features = (
            "• TCP Port Scanning\n"
            "• Multithreaded Scanning\n"
            "• Service Detection\n"
            "• Banner Grabbing\n"
            "• Local OS Detection\n"
            "• Scan History\n"
            "• PDF Report Generation\n"
            "• Email Report Automation\n"
            "• User Authentication"
        )

        features_label = ctk.CTkLabel(
            features_frame,
            text=features,
            justify="left",
            font=ctk.CTkFont(
                size=13
            )
        )

        features_label.pack(
            padx=30,
            pady=(0, 20)
        )

        # =====================================================
        # DISCLAIMER
        # =====================================================

        disclaimer = ctk.CTkLabel(
            self,
            text=(
                "⚠ Authorized Use Only\n\n"
                "Use this tool only on systems and networks "
                "you own or have explicit permission to test."
            ),
            justify="center",
            wraplength=520,
            font=ctk.CTkFont(
                size=12,
                weight="bold"
            )
        )

        disclaimer.pack(
            padx=40,
            pady=20
        )

        # =====================================================
        # CLOSE BUTTON
        # =====================================================

        close_button = ctk.CTkButton(
            self,
            text="Close",
            width=180,
            height=40,
            command=self.destroy
        )

        close_button.pack(
            pady=(0, 25)
        )