import socket

# Dictionary of targets with port ranges
targets = {
    
    "127.0.0.1": (440, 446)
}

for target, (start_port, end_port) in targets.items():
    print(f"\nScanning host {target}...")
    print("-" * 30)

    for port in range(start_port, end_port + 1):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
                sock.settimeout(0.5)
                result = sock.connect_ex((target, port))

                if result == 0:
                    print(f"{target} : Port {port} is OPEN")
                else:
                    print(f"{target} : Port {port} is CLOSED")

        except socket.error:
            print(f"Could not connect to {target}")
            break

print("\nScan completed.")
