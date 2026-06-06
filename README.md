# Network Traffic Monitor

## Overview

Network Traffic Monitor is a Python-based desktop application that monitors network usage in real time.

The application tracks upload and download speeds, displays network statistics through a graphical dashboard, stores logs in SQLite, and exports reports to CSV.

## Features

- Real-time Upload Speed Monitoring
- Real-time Download Speed Monitoring
- Total Data Sent Tracking
- Total Data Received Tracking
- IP Address Detection
- Network Status Monitoring
- SQLite Database Logging
- CSV Report Export
- Start/Stop Monitoring Controls
- Logs Counter Dashboard

## Technologies Used

- Python
- Tkinter
- SQLite3
- Psutil
- Matplotlib

## Project Structure

```text
network-traffic-monitor/
├── app.py
├── dashboard.py
├── graph.py
├── database.py
├── export_logs.py
├── view_logs.py
├── logs.db
└── traffic_report.csv
```

## Installation

```bash
pip install psutil matplotlib
```

## Run

```bash
python3 dashboard.py
```

## Future Enhancements

- Device Scanner
- Embedded Live Graph
- PDF Report Generation
- Network Analytics Dashboard
- Standalone Desktop Application

## Author

Aditya Tribhuwan
BSc Computer Science
SSPU, Pune
