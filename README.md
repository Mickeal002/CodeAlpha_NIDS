Network Intrusion Detection System (NIDS)

Project Overview

This project demonstrates the implementation of a Network Intrusion Detection System (NIDS) using Suricata and Python.

The IDS monitors live network traffic, detects suspicious activities based on custom detection rules, logs security incidents, and visualizes detected attacks using Python dashboards.

This project was developed as part of a Cyber Security Internship.

Features
Live packet inspection using Suricata
Custom IDS rules
ICMP Ping detection
DNS Query detection
HTTP Traffic detection
Real-time alert monitoring
Incident logging
Attack visualization dashboard
Wireshark traffic verification

Technologies Used
Suricata 8
Python 3.13
Matplotlib
Wireshark
Npcap
Windows PowerShell
Project Structure
Suricata-Network-IDS
│
├── config
├── rules
├── scripts
├── logs
├── screenshots
├── README.md
├── requirements.txt
└── LICENSE

Custom Detection Rules

The project contains custom Suricata rules for detecting:

ICMP Ping
DNS Queries
HTTP Traffic

Example:

alert icmp any any -> any any (msg:"ICMP Ping Detected";itype:8;sid:1000001;rev:1;)

Real-Time Alert Monitoring

A Python script continuously watches Suricata's fast.log.

It displays:

Alert name
Protocol
Priority
Source IP
Destination IP
Timestamp

It also stores alerts in:

incident_log.txt

Dashboard

The dashboard parses Suricata alerts and produces a bar chart showing the number of detected attacks.

Example:

ICMP Ping
DNS Queries
HTTP Traffic
Example Output
INTRUSION ALERT DETECTED

Time: 2026-07-15 13:23:41

Alert:
DNS Query Detected

Protocol:
UDP

Source:
172.20.10.2

Destination:
172.20.10.1

Installation

Clone the repository

git clone https://github.com/yourusername/Suricata-Network-IDS.git

Install Python requirements

pip install -r requirements.txt

Install

Suricata
Npcap
Wireshark

Configure:

config/suricata.yaml

Run Suricata

suricata.exe -c config/suricata.yaml -i WiFi

Run alert monitor

python scripts/analyze_alerts.py

Run dashboard

python scripts/dashboard.py

Learning Outcomes

This project demonstrates practical experience with:

Network Intrusion Detection
Packet Inspection
Signature-based Detection
Network Monitoring
Python Automation
Security Incident Logging
Data Visualization
Wireshark Packet Analysis
Sample Dashboard

logs.png 
Screenshot.report.png
Screenshot.analyze.png
Author

Michael Durodola

Aspiring Network Security Engineer