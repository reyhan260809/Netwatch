DASHBOARD_TEMPLATE = r'''<!DOCTYPE html>
<html>
<head>

    <title>NetWatch Dashboard</title>

    <style>

        body {
            font-family: Arial, sans-serif;
            background: #111827;
            color: white;
            margin: 0;
            padding: 30px;
        }

        h1 {
            margin-bottom: 5px;
        }

        .subtitle {
            color: #9ca3af;
            margin-bottom: 30px;
        }

        .card {
            background: #1f2937;
            padding: 20px;
            border-radius: 10px;
            margin-bottom: 25px;
        }

        table {
            width: 100%;
            border-collapse: collapse;
        }

        th, td {
            padding: 12px;
            text-align: left;
            border-bottom: 1px solid #374151;
        }

        th {
            color: #9ca3af;
        }

        .online {
            color: #22c55e;
            font-weight: bold;
        }

        .offline {
            color: #ef4444;
            font-weight: bold;
        }

        .new {
            color: #f59e0b;
            font-weight: bold;
        }

    </style>

</head>

<body>

    <h1>🛡️ NetWatch</h1>

    <div class="subtitle">
        Local Network Security Monitoring
    </div>


    <div class="card">

        <h2>📱 Devices</h2>

        <table>

            <tr>
                <th>IP Address</th>
                <th>MAC Address</th>
                <th>Name</th>
                <th>Status</th>
                <th>First Seen</th>
                <th>Last Seen</th>
            </tr>

            {% for device in devices %}

            <tr>

                <td>{{ device["ip"] }}</td>

                <td>{{ device["mac"] }}</td>

                <td>{{ device["name"] }}</td>

                <td>

                    {% if device["status"] == "ONLINE" %}

                        <span class="online">
                            🟢 ONLINE
                        </span>

                    {% else %}

                        <span class="offline">
                            🔴 OFFLINE
                        </span>

                    {% endif %}

                </td>

                <td>{{ device["first_seen"] }}</td>

                <td>{{ device["last_seen"] }}</td>

            </tr>

            {% endfor %}

        </table>

    </div>


    <div class="card">

        <h2>🚨 Recent Events</h2>

        <table>

            <tr>
                <th>Time</th>
                <th>Type</th>
                <th>IP</th>
                <th>MAC</th>
            </tr>

            {% for event in events %}

            <tr>

                <td>{{ event["time"] }}</td>

                <td>{{ event["type"] }}</td>

                <td>{{ event["ip"] }}</td>

                <td>{{ event["mac"] }}</td>

            </tr>

            {% endfor %}

        </table>

    </div>

</body>
</html>'''
