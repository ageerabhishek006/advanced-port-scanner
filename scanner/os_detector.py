import platform
import socket


class OSDetector:

    def detect_local_os(self):
        """
        Detect the operating system of the machine
        running the scanner.
        """

        system = platform.system()
        release = platform.release()
        version = platform.version()
        machine = platform.machine()

        return {
            "system": system,
            "release": release,
            "version": version,
            "machine": machine
        }

    def get_os_name(self):
        """
        Return a simple operating system name.
        """

        system = platform.system()

        if system == "Windows":
            return "Windows"

        elif system == "Linux":
            return "Linux"

        elif system == "Darwin":
            return "macOS"

        else:
            return system

    def get_hostname(self):
        """
        Get the hostname of the local machine.
        """

        return socket.gethostname()


if __name__ == "__main__":

    detector = OSDetector()

    print("Operating System:",
          detector.get_os_name())

    print("Hostname:",
          detector.get_hostname())

    details = detector.detect_local_os()

    print("Release:",
          details["release"])

    print("Version:",
          details["version"])

    print("Architecture:",
          details["machine"])