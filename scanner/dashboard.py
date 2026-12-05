from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

DB_FILE = "netwatch.db"


def get_data():

    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    # Semua device
    cursor.execute("""
        SELECT *
        FROM devices
        ORDER BY last_seen DESC
    """)

    devices = cursor.fetchall()

    # Event terbaru
    cursor.execute("""
        SELECT *
        FROM events
        ORDER BY time DESC
        LIMIT 20
    """)

    events = cursor.fetchall()

    conn.close()

    return devices, events

def get_history():

    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM device_history
        ORDER BY time DESC
        LIMIT 50
    """)

    history = cursor.fetchall()

    conn.close()

    return history


@app.route("/")

def dashboard():
    devices, events = get_data()
    history = get_history()
    total = len(devices)

    online = sum(
        1 for device in devices
        if device["status"] == "ONLINE"
    )

    offline = sum(
        1 for device in devices
        if device["status"] == "OFFLINE"
    )

    unknown = sum(
        1 for device in devices
        if device["name"] == "Unknown"
    )

    return render_template(
        "dashboard.html",
        devices=devices,
        events=events,
	history=history,
        total=total,
        online=online,
        offline=offline,
        unknown=unknown
    )


if __name__ == "__main__":

    print("NETWATCH DASHBOARD")
    print("Open: http://127.0.0.1:5000")

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
