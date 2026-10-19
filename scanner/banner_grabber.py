import socket


class BannerGrabber:

    def __init__(self, timeout=2):
        self.timeout = timeout

    def grab(self, target, port):
        """Attempt to retrieve a basic service banner."""

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(self.timeout)

        try:
            sock.connect((target, port))

            # Some services send a banner immediately.
            try:
                banner = sock.recv(1024)

                if banner:
                    return banner.decode(
                        "utf-8",
                        errors="ignore"
                    ).strip()

            except socket.timeout:
                pass

        except (socket.timeout, socket.error):
            pass

        finally:
            sock.close()

        return "No banner"


if __name__ == "__main__":

    grabber = BannerGrabber()

    result = grabber.grab(
        "127.0.0.1",
        445
    )

    print("Banner:", result)