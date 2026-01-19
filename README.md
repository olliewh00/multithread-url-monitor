# 🌐 Multi-threaded URL Monitor & Dashboard

A powerful, lightweight solution for monitoring website uptime and latency. Checks multiple URLs concurrently using Python threading and visualizes the data in a real-time Streamlit dashboard.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

---

## ✨ Features

- **🚀 High Performance:** Uses `ThreadPoolExecutor` to monitor multiple sites concurrently without blocking.
- **📊 Interactive Dashboard:** Built with **Streamlit** to visualize response times and status history in real-time.
- **💾 Data Persistence:** Automatically logs all checks to a CSV file (`results.csv`) for historical analysis.
- **🐳 Docker Ready:** Fully containerized environment for easy deployment with `docker-compose`.
- **⏱️ Latency Tracking:** Tracks response times in milliseconds (ms) to identify performance bottlenecks.

---

## 🚀 Quick Start (Recommended)

The easiest way to get up and running is with Docker.

### 1. Requirements
- Docker
- Docker Compose

### 2. Run the Application
```bash
docker-compose up --build
```

### 3. Access the Dashboard
Open your browser and navigate to:
**http://localhost:8501**

The monitor service will run in the background, logging data to `results.csv`, which the dashboard reads live.

---

## 🛠️ Manual Installation (Python)

If you prefer to run it locally without Docker:

### 1. Install Dependencies
```bash
pip install requests streamlit pandas plotly
```

### 2. Configure URLs
Open `monitor.py` and modify the `URLS` list to include the sites you want to track:
```python
URLS = [
    "https://www.google.com",
    "https://www.github.com",
    # Add your URLs here
]
```

### 3. Run the Monitor
Start the monitoring script in one terminal:
```bash
python monitor.py
```

### 4. Run the Dashboard
Start the dashboard in a separate terminal:
```bash
streamlit run app.py
```

---

## 📂 Project Structure

| File | Description |
|------|-------------|
| `monitor.py` | Core script. Multithreaded loop that checks URLs and writes to CSV. |
| `app.py` | Streamlit dashboard application. Visualizes `results.csv`. |
| `results.csv` | Generated data file containing timestamp, URL, status, and latency. |
| `docker-compose.yml` | Orchestrates the monitor and dashboard services. |
| `Dockerfile` | Builds the environment for the monitor service. |

---

## ⚙️ Configuration

You can customize the monitoring behavior by editing variables in `monitor.py`:

- **`URLS`**: List of target websites.
- **`CHECK_interval`**: Time in seconds between check cycles (Default: `10`).
- **`MAX_workers`**: Number of concurrent threads (Default: `5`).

---

## 📝 Example Output

**Console:**
```text
Starting URL monitor with 5 URLs...
Checked 5 URLs at 2026-01-19 14:30:00
Checked 5 URLs at 2026-01-19 14:30:10
```

**CSV Log (`results.csv`):**
```csv
2026-01-19 14:30:00,https://www.google.com,UP,120.5ms
2026-01-19 14:30:00,https://www.github.com,UP,145.2ms
2026-01-19 14:30:00,https://httpsstat.us/500,DOWN,0ms
```

---

Made with ❤️ using Python.
