from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from datetime import datetime
import os
import sys


class PDFReport:

    def __init__(self):

        # Store reports in a writable user folder
        if getattr(sys, "frozen", False):
            base_folder = os.path.join(
                os.environ.get(
                    "LOCALAPPDATA",
                    os.path.expanduser("~")
                ),
                "AdvancedPortScanner"
            )
        else:
            base_folder = os.path.dirname(
                os.path.dirname(
                    os.path.abspath(__file__)
                )
            )

        self.reports_folder = os.path.join(
            base_folder,
            "reports"
        )

        os.makedirs(
            self.reports_folder,
            exist_ok=True
        )

    # ========================================================
    # GENERATE PDF REPORT
    # ========================================================

    def generate_report(
        self,
        target,
        start_port,
        end_port,
        results,
        user_info
    ):

        timestamp = datetime.now()

        filename = (
            f"scan_report_"
            f"{timestamp.strftime('%Y%m%d_%H%M%S')}.pdf"
        )

        filepath = os.path.join(
            self.reports_folder,
            filename
        )

        document = SimpleDocTemplate(
            filepath,
            pagesize=A4,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = getSampleStyleSheet()

        story = []

        # ----------------------------------------------------
        # TITLE
        # ----------------------------------------------------

        story.append(
            Paragraph(
                "<b>Advanced Port Scanner</b>",
                styles["Title"]
            )
        )

        story.append(Spacer(1, 10))

        story.append(
            Paragraph(
                "Cybersecurity Network Scan Report",
                styles["Heading2"]
            )
        )

        story.append(Spacer(1, 20))

        # ----------------------------------------------------
        # USER INFORMATION
        # ----------------------------------------------------

        user_name = user_info.get(
            "name",
            "Unknown"
        )

        emp_id = user_info.get(
            "emp_id",
            "Unknown"
        )

        email = user_info.get(
            "email",
            "Unknown"
        )

        user_data = [
            ["User Name", user_name],
            ["Employee ID", emp_id],
            ["Email", email],
            [
                "Scan Date",
                timestamp.strftime(
                    "%d-%m-%Y %H:%M:%S"
                )
            ]
        ]

        user_table = Table(
            user_data,
            colWidths=[
                1.5 * inch,
                4.8 * inch
            ]
        )

        user_table.setStyle(
            TableStyle([
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey
                ),
                (
                    "BACKGROUND",
                    (0, 0),
                    (0, -1),
                    colors.lightgrey
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (0, -1),
                    "Helvetica-Bold"
                ),
                (
                    "VALIGN",
                    (0, 0),
                    (-1, -1),
                    "TOP"
                ),
                (
                    "PADDING",
                    (0, 0),
                    (-1, -1),
                    7
                )
            ])
        )

        story.append(user_table)

        story.append(Spacer(1, 20))

        # ----------------------------------------------------
        # SCAN INFORMATION
        # ----------------------------------------------------

        scan_data = [
            ["Target", target],
            [
                "Port Range",
                f"{start_port} - {end_port}"
            ],
            [
                "Open Ports",
                str(len(results))
            ]
        ]

        scan_table = Table(
            scan_data,
            colWidths=[
                1.5 * inch,
                4.8 * inch
            ]
        )

        scan_table.setStyle(
            TableStyle([
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.5,
                    colors.grey
                ),
                (
                    "BACKGROUND",
                    (0, 0),
                    (0, -1),
                    colors.lightgrey
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (0, -1),
                    "Helvetica-Bold"
                ),
                (
                    "PADDING",
                    (0, 0),
                    (-1, -1),
                    7
                )
            ])
        )

        story.append(scan_table)

        story.append(Spacer(1, 25))

        # ----------------------------------------------------
        # RESULTS
        # ----------------------------------------------------

        story.append(
            Paragraph(
                "<b>Scan Results</b>",
                styles["Heading2"]
            )
        )

        story.append(Spacer(1, 10))

        if results:

            result_data = [
                [
                    "Port",
                    "State",
                    "Service",
                    "Banner"
                ]
            ]

            for result in results:

                port = str(
                    result.get("port", "-")
                )

                state = str(
                    result.get("state", "-")
                )

                service = str(
                    result.get(
                        "service",
                        "Unknown"
                    )
                )

                banner = str(
                    result.get(
                        "banner",
                        "No banner"
                    )
                )

                # Prevent extremely long banner text
                if len(banner) > 100:
                    banner = banner[:100] + "..."

                result_data.append([
                    port,
                    state,
                    service,
                    banner
                ])

            result_table = Table(
                result_data,
                colWidths=[
                    0.7 * inch,
                    0.8 * inch,
                    1.3 * inch,
                    3.5 * inch
                ],
                repeatRows=1
            )

            result_table.setStyle(
                TableStyle([
                    (
                        "GRID",
                        (0, 0),
                        (-1, -1),
                        0.5,
                        colors.grey
                    ),
                    (
                        "BACKGROUND",
                        (0, 0),
                        (-1, 0),
                        colors.lightgrey
                    ),
                    (
                        "FONTNAME",
                        (0, 0),
                        (-1, 0),
                        "Helvetica-Bold"
                    ),
                    (
                        "VALIGN",
                        (0, 0),
                        (-1, -1),
                        "TOP"
                    ),
                    (
                        "FONTSIZE",
                        (0, 0),
                        (-1, -1),
                        8
                    ),
                    (
                        "PADDING",
                        (0, 0),
                        (-1, -1),
                        5
                    )
                ])
            )

            story.append(result_table)

        else:

            story.append(
                Paragraph(
                    "No open ports were detected.",
                    styles["Normal"]
                )
            )

        story.append(Spacer(1, 30))

        # ----------------------------------------------------
        # FOOTER
        # ----------------------------------------------------

        story.append(
            Paragraph(
                "Generated by Advanced Port Scanner",
                styles["Normal"]
            )
        )

        story.append(Spacer(1, 5))

        story.append(
            Paragraph(
                "For authorized cybersecurity testing only.",
                styles["Normal"]
            )
        )

        # ----------------------------------------------------
        # BUILD PDF
        # ----------------------------------------------------

        document.build(story)

        return filepath


# ============================================================
# TEST
# ============================================================

if __name__ == "__main__":

    report = PDFReport()

    test_user = {
        "name": "Test User",
        "emp_id": "EMP001",
        "email": "test@example.com"
    }

    test_results = [
        {
            "port": 135,
            "state": "OPEN",
            "service": "Unknown",
            "banner": "No banner"
        },
        {
            "port": 445,
            "state": "OPEN",
            "service": "SMB",
            "banner": "No banner"
        }
    ]

    file_path = report.generate_report(
        target="127.0.0.1",
        start_port=1,
        end_port=1024,
        results=test_results,
        user_info=test_user
    )

    print(
        "PDF generated successfully:"
    )

    print(file_path)