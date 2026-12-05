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

### 1. Clone the Repository

```bash
git clone https://github.com/reyhan260809/Netwatch.git
```

### 2. Navigate to the Project Directory

```bash
cd Netwatch
```

### 3. Create a Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Netwatch requires two separate terminals to run the scanner and dashboard simultaneously.

### Terminal 1 — Run the Network Scanner

```bash
cd Netwatch/scanner
source ../.venv/bin/activate
python3 scanner.py
```

The scanner will start monitoring devices on the local network.

### Terminal 2 — Run the Web Dashboard

```bash
cd Netwatch/scanner
source ../.venv/bin/activate
python3 dashboard.py
```

Once the dashboard is running, open your browser and visit:

```text
http://127.0.0.1:5000
```

**Note:** Scapy may require elevated privileges for network scanning. Only monitor networks and devices you are authorized to manage.

## Security Notice

Netwatch is intended for monitoring networks that you own or have permission to monitor.

Device information and monitoring databases are stored locally and should not be shared publicly.

## Project Status

Netwatch is an ongoing personal learning project focused on Python programming, network monitoring, and cybersecurity.

---

**Author:** [@reyhan260809](https://github.com/reyhan260809)


Dashboard Preview

![Netwatch Dashboard](screenshots/dashboard.png)
