from port_scanner import PortScanner


scanner = PortScanner(
    target="127.0.0.1",
    start_port=1,
    end_port=1024
)

results = scanner.scan()

print("\nScan Results")
print("-" * 60)

if results:

    for result in results:

        print(
            f"Port {result['port']} - "
            f"{result['state']} - "
            f"{result['service']} - "
            f"{result['banner']}"
        )

else:

    print("No open ports found.")