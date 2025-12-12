# 🚀 Quick Start Guide

## Option 1: Local Installation (Recommended for Development)

### Step 1: Install Dependencies
```bash
cd /home/pradeep/Charm
pip install -r requirements.txt
```

### Step 2: Run the Application
```bash
streamlit run app.py
```

This will open the dashboard at `http://localhost:8501`

### Step 3: Initialize and Explore
1. Click the **"🚀 Initialize System"** button in the sidebar
2. Select a User ID from the dropdown
3. Explore the different tabs to see recommendations and analytics

---

## Option 2: Docker Deployment (Production)

### Step 1: Build Docker Image
```bash
cd /home/pradeep/Charm
docker build -t music-recommender .
```

### Step 2: Run with Docker Compose
```bash
docker-compose up
```

The application will be available at `http://localhost:8501`

### Step 3: Stop the Container
```bash
docker-compose down
```

---

## Option 3: Running Setup Script

```bash
cd /home/pradeep/Charm
bash setup.sh
streamlit run app.py
```

---

## Default Configuration

- **Spark UI URL**: `http://localhost:4040`
- **Streamlit URL**: `http://localhost:8501`
- **Minimum Rating for Recommendations**: 4/5
- **Number of Recommendations**: 10 songs

---

## File Descriptions

| File | Purpose |
|------|---------|
| `app.py` | Main Streamlit application with dashboard UI |
| `spark_utils.py` | PySpark functions for data processing |
| `config.py` | Configuration settings |
| `advanced_recommendations.py` | Advanced ML algorithms (optional) |
| `requirements.txt` | Python package dependencies |
| `Dockerfile` | Container configuration |
| `docker-compose.yml` | Multi-container orchestration |
| `setup.sh` | Automated setup script |

---

## Common Commands

```bash
# Check installed packages
pip list | grep -E "pyspark|streamlit|pandas"

# Run tests
python -m pytest tests/

# Check Spark version
python -c "import pyspark; print(pyspark.__version__)"

# View logs
tail -f logs/app.log
```

---

## System Requirements

- Python 3.8+
- Java 8 or higher (for PySpark)
- At least 2GB RAM
- Recommended: 4GB+ RAM for larger datasets

---

## Troubleshooting

### Dashboard shows "Connection Error"
```bash
# Check if Spark is running
jps -l

# Kill and restart
pkill -f spark
streamlit run app.py
```

### Port 8501 already in use
```bash
# Use different port
streamlit run app.py --server.port 8502
```

### PySpark initialization fails
```bash
# Install Java
# Ubuntu/Debian:
sudo apt-get install default-jdk

# macOS:
brew install openjdk
```

---

## Features Demo

### 📊 Dashboard Tab
- User statistics (songs listened, average rating)
- Listening history
- Detailed user metrics

### 🎵 Recommendations Tab
- Personalized song recommendations
- Recommendation scores
- Similar user analysis

### 📈 Analytics Tab
- Platform-wide statistics
- Top users ranking
- Average metrics

### 🏆 Top Songs Tab
- Best-rated songs
- Most-played songs
- Song popularity metrics

---

## Architecture Overview

```
┌─────────────────────┐
│  Streamlit Frontend  │ ◄─── Browser (http://localhost:8501)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   app.py            │ ◄─── Dashboard & UI
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   spark_utils.py    │ ◄─── Data Processing
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│   PySpark Engine    │ ◄─── Distributed Computing
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  dataset/songs.csv  │ ◄─── Data Source
└─────────────────────┘

Spark Web UI: http://localhost:4040
```

---

## Next Steps

1. ✅ Install dependencies
2. ✅ Run the application
3. ✅ Initialize the system
4. ✅ Explore recommendations
5. ✅ Monitor with Spark Web UI
6. ✅ Customize configuration in `config.py`
7. ✅ Deploy with Docker (optional)

---

## Support & Documentation

- Streamlit Docs: https://docs.streamlit.io
- PySpark Docs: https://spark.apache.org/docs/latest/api/python/
- GitHub Issues: Report any issues

---

Happy streaming! 🎵
