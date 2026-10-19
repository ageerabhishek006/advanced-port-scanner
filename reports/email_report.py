import os
import smtplib

from email.message import EmailMessage


class EmailReport:

    def __init__(self):

        # Read email settings from environment variables
        self.smtp_server = os.getenv(
            "SCANNER_SMTP_SERVER"
        )

        self.smtp_port = int(
            os.getenv(
                "SCANNER_SMTP_PORT",
                "587"
            )
        )

        self.sender_email = os.getenv(
            "SCANNER_EMAIL"
        )

        self.sender_password = os.getenv(
            "SCANNER_EMAIL_PASSWORD"
        )

    # ========================================================
    # SEND PDF REPORT
    # ========================================================

    def send_report(
        self,
        recipient_email,
        pdf_path,
        target
    ):

        # ----------------------------------------------------
        # CHECK CONFIGURATION
        # ----------------------------------------------------

        if not self.smtp_server:
            return False, (
                "SMTP server is not configured."
            )

        if not self.sender_email:
            return False, (
                "Sender email is not configured."
            )

        if not self.sender_password:
            return False, (
                "Email password/app password is not configured."
            )

        if not os.path.exists(pdf_path):
            return False, (
                "PDF report file was not found."
            )

        # ----------------------------------------------------
        # CREATE EMAIL
        # ----------------------------------------------------

        message = EmailMessage()

        message["Subject"] = (
            f"Advanced Port Scanner Report - {target}"
        )

        message["From"] = self.sender_email

        message["To"] = recipient_email

        message.set_content(
            f"""
Hello,

Please find attached the Advanced Port Scanner
report for the authorized target:

Target: {target}

The PDF report contains the scan results,
detected services and banner information.

Regards,
Advanced Port Scanner
"""
        )

        # ----------------------------------------------------
        # ATTACH PDF
        # ----------------------------------------------------

        with open(
            pdf_path,
            "rb"
        ) as pdf_file:

            pdf_data = pdf_file.read()

        message.add_attachment(
            pdf_data,
            maintype="application",
            subtype="pdf",
            filename=os.path.basename(
                pdf_path
            )
        )

        # ----------------------------------------------------
        # SEND EMAIL
        # ----------------------------------------------------

        try:

            with smtplib.SMTP(
                self.smtp_server,
                self.smtp_port
            ) as server:

                server.starttls()

                server.login(
                    self.sender_email,
                    self.sender_password
                )

                server.send_message(
                    message
                )

            return True, (
                "Email sent successfully."
            )

        except Exception as error:

            return False, (
                f"Email sending failed: {error}"
            )