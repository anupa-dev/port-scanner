import socket

def scan_ports(host, start_port, end_port):
    results = []

    # Common port names - so we can show "HTTP" instead of just "80"
    service_names = {
        21: "FTP",
        22: "SSH",
        23: "Telnet",
        25: "SMTP",
        53: "DNS",
        80: "HTTP",
        110: "POP3",
        143: "IMAP",
        443: "HTTPS",
        3306: "MySQL",
        5432: "PostgreSQL",
        8080: "HTTP-Alt",
        8443: "HTTPS-Alt",
    }

    for port in range(start_port, end_port + 1):
        try:
            # Create a socket - think of it as a "hand" that knocks on doors
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            # Don't wait more than 0.5 seconds per port
            sock.settimeout(0.5)

            # Try to connect - returns 0 if successful (door opened)
            result = sock.connect_ex((host, port))

            if result == 0:
                status = "open"
            else:
                status = "closed"

            results.append({
                "port": port,
                "status": status,
                "service": service_names.get(port, "Unknown")
            })

            sock.close()

        except Exception as e:
            results.append({
                "port": port,
                "status": "error",
                "service": "Unknown"
            })

    return results