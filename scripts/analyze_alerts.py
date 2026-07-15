import os
import re
import time
from datetime import datetime

FAST_LOG = r"C:\SuricataLab\logs\fast.log"
INCIDENT_LOG = r"C:\SuricataLab\incident_log.txt"

print("=" * 65)
print("           SURICATA REAL-TIME ALERT MONITOR")
print("=" * 65)
print("Monitoring Suricata alerts...\n")

while not os.path.exists(FAST_LOG):
    print("Waiting for fast.log...")
    time.sleep(2)

with open(FAST_LOG, "r") as logfile:
    logfile.seek(0, 2)

    while True:

        line = logfile.readline()

        if not line:
            time.sleep(0.5)
            continue

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Signature
        sig = re.search(r"\] (.*?) \[\*\*\]", line)

        # Priority
        pri = re.search(r"Priority:\s*(\d+)", line)

        # Protocol
        proto = re.search(r"\{(.*?)\}", line)

        # Source and Destination
        addr = re.search(r"\}\s*(.*?)\s*->\s*(.*)", line)

        print("\n" + "=" * 65)
        print("🚨 INTRUSION ALERT DETECTED")
        print("=" * 65)
        print(f"Time      : {timestamp}")

        if sig:
            print(f"Alert     : {sig.group(1)}")

        if pri:
            print(f"Priority  : {pri.group(1)}")

        if proto:
            print(f"Protocol  : {proto.group(1)}")

        if addr:
            print(f"Source    : {addr.group(1)}")
            print(f"Destination: {addr.group(2)}")

        print("=" * 65)

        with open(INCIDENT_LOG, "a") as out:
            out.write(f"[{timestamp}] {line}")