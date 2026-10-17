<div align="center">

# ⚡ CyberPulse CLI
**A Real-Time Cyberpunk Terminal System & Network Diagnostics Dashboard**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-8b5cf6?style=for-the-badge)

</div>

---

## 🚀 Overview
**CyberPulse** is a lightweight, zero-latency command-line hardware monitor built in Python. It taps directly into system sensors using `psutil` and renders a live, color-coded telemetry interface in the terminal using `rich`.

### ✨ Key Features
* **Per-Core CPU Telemetry:** Live load percentages and clock frequencies with dynamic color thresholds.
* **Memory & Storage Analytics:** Real-time RAM, Swap, and root disk utilization bars.
* **Network I/O Tracking:** Monitors cumulative uplink and downlink bandwidth.
* **Process Leaderboard:** Automatically ranks top running processes by memory consumption.
* **Cross-Platform:** Works seamlessly across Windows, Linux, and macOS.

---

## 🛠️ Installation & Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com/bhargavridam-alt/cyberpulse.git
   cd cyberpulse
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the dashboard:**
   ```bash
   python cyberpulse.py
   ```
   *(Press `Ctrl+C` at any time to exit cleanly.)*

---

## 🧰 Built With
* [Python](https://www.python.org/) — Core systems logic
* [Psutil](https://github.com/giampaolo/psutil) — Cross-platform process and system utilities
* [Rich](https://github.com/Textualize/rich) — Terminal rendering and live layouts
