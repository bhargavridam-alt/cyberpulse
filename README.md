<div align="center">

# CyberPulse CLI
**A Real-Time Cyberpunk Terminal System & Network Diagnostics Dashboard**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-macOS%20%7C%20Linux%20%7C%20Windows-0ea5e9?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-10b981?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-8b5cf6?style=for-the-badge)

</div>

---

## Overview
**CyberPulse** is a lightweight, zero-latency command-line hardware monitor built in Python. It taps directly into system sensors using `psutil` and renders a live, color-coded telemetry interface in the terminal using `rich`.

###  Key Features
* **Per-Core CPU Telemetry:** Live load percentages and clock frequencies with dynamic color thresholds.
* **Memory & Storage Analytics:** Real-time RAM, Swap, and root disk utilization bars.
* **Network I/O Tracking:** Monitors cumulative uplink and downlink bandwidth.
* **Process Leaderboard:** Automatically ranks top running processes by memory consumption.
* **Cross-Platform:** Works seamlessly across macOS (Apple Silicon & Intel), Linux, and Windows.

---

## Foolproof Installation & Quick Start

Modern macOS and Linux systems require a Python **virtual environment (`venv`)** so packages install cleanly without permission or `pip not found` errors. 

### macOS &  Linux (One-Click Terminal Block)
Open your Terminal, copy and paste this entire block, and press **Enter**:

```bash
git clone [https://github.com/bhargavridam-alt/cyberpulse.git](https://github.com/bhargavridam-alt/cyberpulse.git)
cd cyberpulse
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python cyberpulse.py
```

---

###  Windows (PowerShell)
Open PowerShell, copy and paste this entire block, and press **Enter**:

```powershell
git clone [https://github.com/bhargavridam-alt/cyberpulse.git](https://github.com/bhargavridam-alt/cyberpulse.git)
cd cyberpulse
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python cyberpulse.py
```

*(Press **`Ctrl + C`** at any time to exit the dashboard cleanly.)*

---

## 🔄 How to Launch It Again Later
Once you have installed CyberPulse once, you do **not** need to reinstall the requirements. Whenever you open a new terminal window, run:

**macOS / Linux:**
```bash
cd cyberpulse
./.venv/bin/python cyberpulse.py
```

**Windows:**
```powershell
cd cyberpulse
.\.venv\Scripts\python.exe cyberpulse.py
```

---

## 🩺 Troubleshooting Common Issues

| Error Message | Why It Happens | Instant Fix |
| :--- | :--- | :--- |
| `zsh: command not found: python` or `pip` | macOS uses `python3` by default instead of `python`. | Run `python3 -m venv .venv` and then `source .venv/bin/activate` before running `pip` or `python`. |
| `error: externally-managed-environment` | Homebrew/macOS blocks installing packages globally outside a virtual environment (PEP 668). | Activate the virtual environment first with `python3 -m venv .venv && source .venv/bin/activate`. |
| `ModuleNotFoundError: No module named 'psutil'` | The script was run using system Python instead of the virtual environment where dependencies were installed. | Run `./.venv/bin/python cyberpulse.py` (macOS/Linux) or activate `.venv` first. |
| `xcrun: error: invalid active developer path` | macOS needs Xcode Command Line Tools to run `git` or `python3`. | Run `xcode-select --install` in your Mac Terminal. |

---

## Built With
* [Python](https://www.python.org/) — Core systems logic
* [Psutil](https://github.com/giampaolo/psutil) — Cross-platform process and system utilities
* [Rich](https://github.com/Textualize/rich) — Terminal rendering and live layouts

---

<div align="center">
  Developed by <a href="https://github.com/bhargavridam-alt">Ridam</a> ⚡
</div>
