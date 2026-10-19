import socket
from concurrent.futures import ThreadPoolExecutor, as_completed

from scanner.service_detector import ServiceDetector
from scanner.banner_grabber import BannerGrabber


class PortScanner:

    def __init__(self, target, start_port, end_port, max_workers=100):
        self.target = target
        self.start_port = start_port
        self.end_port = end_port
        self.max_workers = max_workers

        self.results = []

        self.service_detector = ServiceDetector()
        self.banner_grabber = BannerGrabber()

        # Used to stop the scan
        self.stop_requested = False

    def stop(self):
        """Request the scanner to stop."""
        self.stop_requested = True

    def scan_port(self, port):
        """Scan a single TCP port."""

        # Check stop request before scanning
        if self.stop_requested:
            return None

        sock = socket.socket(
            socket.AF_INET,
            socket.SOCK_STREAM
        )

        sock.settimeout(0.5)

        try:
            result = sock.connect_ex(
                (self.target, port)
            )

            if result == 0:

                service = self.service_detector.get_service(
                    port
                )

                banner = self.banner_grabber.grab(
                    self.target,
                    port
                )

                return {
                    "port": port,
                    "state": "OPEN",
                    "service": service,
                    "banner": banner
                }

        except socket.error:
            pass

        finally:
            sock.close()

        return None

    def scan(self):
        """Scan the requested TCP port range."""

        self.results = []

        ports = range(
            self.start_port,
            self.end_port + 1
        )

        with ThreadPoolExecutor(
            max_workers=self.max_workers
        ) as executor:

            futures = []

            for port in ports:

                # Stop submitting new ports
                if self.stop_requested:
                    break

                future = executor.submit(
                    self.scan_port,
                    port
                )

                futures.append(future)

            # Collect completed results
            for future in as_completed(futures):

                if self.stop_requested:
                    break

                try:
                    result = future.result()

                    if result:
                        self.results.append(result)

                except Exception:
                    pass

        self.results.sort(
            key=lambda x: x["port"]
        )

        return self.results