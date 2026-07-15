import re
from collections import Counter
import matplotlib.pyplot as plt

FAST_LOG = r"C:\SuricataLab\logs\fast.log"

alerts = []

with open(FAST_LOG, "r") as file:
    for line in file:

        # Extract alert name
        match = re.search(r"\[\d+:\d+:\d+\]\s(.+?)\s\[\*\*\]", line)

        if match:
            alerts.append(match.group(1))

if len(alerts) == 0:
    print("No alerts found.")
    exit()

counts = Counter(alerts)

names = list(counts.keys())
values = list(counts.values())

plt.figure(figsize=(10,6))

plt.bar(names, values)

plt.title("Suricata Detected Attacks")
plt.xlabel("Attack Type")
plt.ylabel("Number of Alerts")

plt.xticks(rotation=20)

plt.tight_layout()

plt.show()


