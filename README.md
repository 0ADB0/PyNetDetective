# PyNetDetective 🕵️‍♂️

**PyNetDetective** is a Python-based network scanner that identifies all devices connected to your Wi-Fi or LAN. It uses ARP (Address Resolution Protocol) requests to discover active hosts and employs an online API to determine the manufacturer (Vendor) of each device (e.g., Apple, Samsung, Intel).

It acts as a digital detective, revealing exactly who and what is lurking on your network.

## 📌 Features

- **ARP Scanning:** Fast and accurate Layer 2 discovery.
- **Vendor Lookup:** Automatically identifies the device manufacturer using its MAC address.
- **Clean Interface:** outputs results in a readable table format.
- **Privacy check:** Helps you find unauthorized devices on your network.

## ⚙️ Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/0ADB0/PyNetDetective.git](https://github.com/0ADB0/PyNetDetective.git)
   cd PyNetDetective

🚀 Usage
Note: This tool requires root or administrator privileges because it crafts raw network packets.

Syntax
Bash

sudo python net_detective.py -t <IP_RANGE>
Example
To scan the entire local network (e.g., standard home Wi-Fi):

Bash

sudo python net_detective.py -t 192.168.1.1/24
📝 Example Output
Plaintext

[*] Scanning Network: 192.168.1.1/24
[*] Please wait, identifying devices...

IP Address           MAC Address          Manufacturer
-----------------------------------------------------------------
192.168.1.1          c0:25:e9:xx:xx:xx    TP-Link Technologies
192.168.1.15         ac:bc:32:xx:xx:xx    Apple, Inc.
192.168.1.22         98:f2:b3:xx:xx:xx    Intel Corporate
192.168.1.101        50:02:91:xx:xx:xx    Espressif Inc.
⚠️ Disclaimer
This tool is strictly for educational purposes and for monitoring networks you own or have permission to access. Scanning unauthorized networks may be illegal.