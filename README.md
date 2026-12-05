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

### 1. Clone Repository

```bash
git clone https://github.com/reyhan260809/Netwatch.git
```

### 2. Masuk ke Folder Project

```bash
cd Netwatch
```

### 3. Buat Virtual Environment

```bash
python3 -m venv .venv
```

### 4. Aktifkan Virtual Environment

```bash
source .venv/bin/activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Netwatch membutuhkan dua terminal untuk menjalankan scanner dan dashboard secara bersamaan.

### Terminal 1 — Menjalankan Scanner

```bash
cd Netwatch/scanner
source ../.venv/bin/activate
python3 scanner.py
```

Scanner akan mulai memantau perangkat pada jaringan lokal.

### Terminal 2 — Menjalankan Dashboard

```bash
cd Netwatch/scanner
source ../.venv/bin/activate
python3 dashboard.py
```

Setelah dashboard berjalan, buka browser dan kunjungi:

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
