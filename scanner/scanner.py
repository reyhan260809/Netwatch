from scapy.all import ARP, Ether, srp
import sqlite3
import time
from datetime import datetime

# ==============================
# NETWATCH CONFIGURATION
# ==============================

NETWORK = "192.168.100.0/24"
SCAN_INTERVAL = 10
DB_FILE = "netwatch.db"


# ==============================
# DATABASE CONNECTION
# ==============================

def get_connection():
    conn = sqlite3.connect(DB_FILE, timeout=10)

    # Membantu mengurangi database locked
    conn.execute("PRAGMA journal_mode=WAL")

    return conn


# ==============================
# INITIALIZE DATABASE
# ==============================

def init_database():

    conn = get_connection()
    cursor = conn.cursor()

    # Device database
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS devices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ip TEXT,
            mac TEXT UNIQUE,
            name TEXT,
            first_seen TEXT,
            last_seen TEXT,
            status TEXT
        )
    """)

    # Security events
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            type TEXT,
            ip TEXT,
            mac TEXT
        )
    """)

    # Device history
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS device_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            ip TEXT,
            mac TEXT,
            status TEXT
        )
    """)

    conn.commit()
    conn.close()


# ==============================
# SAVE EVENT
# ==============================

def save_event(event_type, ip, mac):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO events
        (time, type, ip, mac)
        VALUES (?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        event_type,
        ip,
        mac
    ))

    conn.commit()
    conn.close()


# ==============================
# SAVE DEVICE HISTORY
# ==============================

def save_history(ip, mac, status):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO device_history
        (time, ip, mac, status)
        VALUES (?, ?, ?, ?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        ip,
        mac,
        status
    ))

    conn.commit()
    conn.close()


# ==============================
# UPDATE DEVICE
# ==============================

def update_device(ip, mac, name, status):

    conn = get_connection()
    cursor = conn.cursor()

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    cursor.execute(
        "SELECT mac FROM devices WHERE mac = ?",
        (mac,)
    )

    result = cursor.fetchone()

    if result is None:

        cursor.execute("""
            INSERT INTO devices
            (ip, mac, name, first_seen, last_seen, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            ip,
            mac,
            name,
            now,
            now,
            status
        ))

    else:

        cursor.execute("""
            UPDATE devices
            SET ip = ?,
                name = ?,
                last_seen = ?,
                status = ?
            WHERE mac = ?
        """, (
            ip,
            name,
            now,
            status,
            mac
        ))

    conn.commit()
    conn.close()


# ==============================
# NETWORK SCANNER
# ==============================

def scan_network():

    packet = (
        Ether(dst="ff:ff:ff:ff:ff:ff")
        / ARP(pdst=NETWORK)
    )

    answered = srp(
        packet,
        timeout=2,
        verbose=False
    )[0]

    devices = {}

    for sent, received in answered:

        ip = received.psrc
        mac = received.hwsrc

        devices[mac] = ip

    return devices


# ==============================
# START NETWATCH
# ==============================

init_database()

previous_devices = {}

print()
print("NETWATCH v0.9")
print("=" * 55)
print("Network :", NETWORK)
print("Interval:", SCAN_INTERVAL, "seconds")
print("Database:", DB_FILE)
print("Features: Device History + SQLite WAL")
print("Press CTRL+C to stop")
print("=" * 55)


# ==============================
# MONITORING LOOP
# ==============================

try:

    while True:

        current_devices = scan_network()

        current_time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        print()
        print(f"[{current_time}] Scanning...")
        print("-" * 55)

        # ==================================
        # CHECK ONLINE DEVICES
        # ==================================

        for mac, ip in current_devices.items():

            if mac not in previous_devices:

                status = "ONLINE"

                print("🆕 NEW DEVICE")
                print("IP  :", ip)
                print("MAC :", mac)

                save_event(
                    "DEVICE_ONLINE",
                    ip,
                    mac
                )

                save_history(
                    ip,
                    mac,
                    "ONLINE"
                )

            else:

                status = "ONLINE"

                print("🟢 ONLINE")
                print("IP  :", ip)
                print("MAC :", mac)

            update_device(
                ip,
                mac,
                "Unknown",
                status
            )

            print("-" * 55)

        # ==================================
        # CHECK OFFLINE DEVICES
        # ==================================

        for mac, ip in previous_devices.items():

            if mac not in current_devices:

                print("🔴 OFFLINE")
                print("IP  :", ip)
                print("MAC :", mac)
                print("-" * 55)

                save_event(
                    "DEVICE_OFFLINE",
                    ip,
                    mac
                )

                save_history(
                    ip,
                    mac,
                    "OFFLINE"
                )

                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute("""
                    UPDATE devices
                    SET status = ?
                    WHERE mac = ?
                """, (
                    "OFFLINE",
                    mac
                ))

                conn.commit()
                conn.close()

        # ==================================
        # UPDATE PREVIOUS DEVICES
        # ==================================

        previous_devices = current_devices

        print(
            f"Total device terdeteksi: "
            f"{len(current_devices)}"
        )

        time.sleep(SCAN_INTERVAL)


# ==============================
# STOP NETWATCH
# ==============================

except KeyboardInterrupt:

    print()
    print("NetWatch stopped.")

    save_event(
        "SYSTEM_STOP",
        "-",
        "-"
    )
