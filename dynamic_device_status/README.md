#  Dynamic Device Status Dashboard

A full-stack **Flask + PostgreSQL + JavaScript** web application that displays real-time **device status (Online/Offline)** for multiple companies.

This project is built as part of the **KLVIN.ai Capstone Project** to demonstrate problem-solving, backend–frontend integration, and live data simulation skills.

---

##  Overview

This dashboard allows users to:
- View all companies and their devices
- Monitor which devices are **Online** or **Offline**
- Auto-refresh device statuses every few seconds
- Simulate real-time device data updates using a background script

---

##  How It Works

1. **Backend (Flask + PostgreSQL)**
   - Stores company, device, and device reading data.
   - Exposes REST APIs to the frontend for fetching device statuses.
   - Calculates Online/Offline state based on the last reading timestamp.

2. **Frontend (HTML + CSS + JS)**
   - Calls the Flask API every few seconds.
   - Displays all devices with color-coded statuses.
   - Shows notifications when devices go from **Offline → Online**.

3. **Simulator Script (`simulator.py`)**
   - Continuously inserts random device readings into the database.
   - Used to mimic IoT devices sending live data.

---

## ⚙️ Setup Instructions

### 1️ Clone the Repository
```bash
git clone https://github.com/Veeresh8008/dynamic_device_status.git
cd dynamic_device_status
