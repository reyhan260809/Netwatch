    # Netwatch

**Netwatch** is a personal network monitoring project built with Python. It helps monitor devices connected to a local network and view their status through a web-based dashboard.

## Features

- Monitor devices on a local network
- Display device IP and MAC addresses
- Track device online and offline status
- Record device activity history
- View recent network events
- Web-based monitoring dashboard

## Technologies

- **Python** – Main programming language
- **Scapy** – Network packet and device discovery
- **Flask** – Web dashboard framework
- **SQLite** – Local database

## Project Structure

```text
Netwatch/
├── .gitignore
├── README.md
└── scanner/
    ├── scanner.py
    ├── dashboard.py
    └── templates/
        ├── dashboard.html
        └── dashboard.py
```

## Requirements

- Linux operating system
- Python 3
- Required Python libraries

## Installation

Clone the repository:

```bash
git clone https://github.com/reyhan260809/Netwatch.git
```

Enter the project directory:

```bash
cd Netwatch
```

Create a Python virtual environment:

```bash
python3 -m venv .venv
```

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Netwatch requires two terminal sessions.

**Terminal 1 – Start the Scanner**

```bash
cd Netwatch/scanner
source ../.venv/bin/activate
python3 scanner.py
```

**Terminal 2 – Start the Dashboard**

```bash
cd Netwatch/scanner
source ../.venv/bin/activate
python3 dashboard.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000
```

Keep both processes running while using Netwatch.

Open another terminal, enter the scanner directory, and start the dashboard:

```bash
cd Netwatch/scanner
python3 dashboard.py
```

Open the dashboard in your browser:

```text
http://127.0.0.1:5000
```

## Security Notice

Netwatch is intended for monitoring networks that you own or have permission to monitor.

Device information and monitoring databases are stored locally and should not be shared publicly.

## Project Status

Netwatch is an ongoing personal learning project focused on Python programming, network monitoring, and cybersecurity.

---

**Author:** [@reyhan260809](https://github.com/reyhan260809)

## Dashboard Preview

![Netwatch Dashboard](screenshots/Screenshot_2026-12-05_06_25_12.png)
