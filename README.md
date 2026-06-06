
# Port Scanner

A network reconnaissance tool that scans any IP address for open ports and identifies running services. Built with Python and Flask, featuring a terminal-styled web interface.

## Screenshot

![Port Scanner UI](screenshot.png)

## What it does

You enter a target IP address and a port range. The tool attempts a TCP connection on each port and reports whether it is open or closed. Open ports are matched against a list of known services so you can see what is running (HTTP, SSH, FTP, MySQL, etc.).

## Tech Stack

- Python 3
- Flask (web framework)
- Python socket library (networking)
- HTML and CSS (frontend, no frameworks)

## Project Structure

    port-scanner/
    ├── app.py              # Flask backend and API routes
    ├── scanner.py          # Core port scanning logic
    ├── templates/
    │   └── index.html      # Frontend UI
    ├── .gitignore
    ├── LICENSE
    └── README.md

## Setup and Run

Make sure you have Python 3 installed.

1. Clone the repository
git clone https://github.com/anupa-dev/port-scanner.git
cd port-scanner

2. Install Flask
pip install flask

3. Start the app
python app.py

4. Open your browser and visit
http://127.0.0.1:5000/

## How to use

- Enter a target IP address in the first field
- To scan your own machine use 127.0.0.1
- Set a start and end port (example: 1 to 500)
- Click Initiate Scan and wait for results
- The results table shows each port, its status, and the service name if known

## How it works

The scanner uses Python's built-in socket library. For each port in the given range, it creates a TCP socket and attempts a connection using connect_ex(). If the call returns 0, the port is open. If it returns anything else, the port is closed. Each socket has a 0.5 second timeout to keep scanning fast. Results are sent back to the browser as JSON and rendered in the UI.

## Disclaimer

This tool is intended for educational purposes only. Only scan IP addresses you own or have explicit permission to scan.