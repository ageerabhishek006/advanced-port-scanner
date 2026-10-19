import socket


class ServiceDetector:

    COMMON_SERVICES = {
        20: "FTP-Data",
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        445: "SMB",
        3306: "MySQL",
        3389: "RDP",
        5432: "PostgreSQL",
        8080: "HTTP-Proxy"
    }

    def get_service(self, port):
        """Return the commonly associated service for a port."""
        return self.COMMON_SERVICES.get(
            port,
            "Unknown"
        )

    def grab_banner(self, target, port):
        """Try to retrieve a basic service banner."""

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(1)

        try:
            sock.connect((target, port))

            banner = sock.recv(1024)

            if banner:
                return banner.decode(
                    "utf-8",
                    errors="ignore"
                ).strip()

        except (socket.timeout, socket.error):
            pass

        finally:
            sock.close()

        return "No banner"


if __name__ == "__main__":

    detector = ServiceDetector()

    print("Port 80:", detector.get_service(80))
    print("Port 22:", detector.get_service(22))
    print("Port 9999:", detector.get_service(9999))