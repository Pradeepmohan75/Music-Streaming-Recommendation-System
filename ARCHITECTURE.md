# 📊 Music Streaming Recommendation System - Complete Documentation

## 🎯 Project Overview

A full-featured **Music Streaming Recommendation Dashboard** built with:
- **PySpark** - Distributed data processing and analytics
- **Streamlit** - Interactive web dashboard
- **Spark Web UI** - Real-time job monitoring
- **Collaborative Filtering** - Intelligent recommendation engine

---

## 📁 Project Structure

```
/home/pradeep/Charm/
├── dataset/
│   └── songs.csv                    # Music dataset (9,852 records)
│
├── Core Application Files:
│   ├── app.py                       # Main Streamlit dashboard
│   ├── spark_utils.py               # PySpark data processing functions
│   ├── advanced_recommendations.py  # Advanced ML algorithms (ALS, etc)
│   ├── config.py                    # Configuration settings
│   └── config_example.py            # Configuration template
│
├── Deployment & Setup:
│   ├── requirements.txt             # Python dependencies
│   ├── Dockerfile                   # Docker container config
│   ├── docker-compose.yml           # Multi-container orchestration
│   ├── setup.sh                     # Automated setup script
│   └── run.sh                       # Interactive run menu
│
├── Testing & Documentation:
│   ├── test_spark_utils.py          # Unit tests
│   ├── README.md                    # Full documentation
│   ├── QUICKSTART.md                # Quick start guide
│   └── ARCHITECTURE.md              # This file
```

---

## 🚀 Quick Start

### Method 1: Direct Execution
```bash
cd /home/pradeep/Charm
pip install -r requirements.txt
streamlit run app.py
```

### Method 2: Using Run Script
```bash
cd /home/pradeep/Charm
chmod +x run.sh
./run.sh
```

### Method 3: Docker Deployment
```bash
cd /home/pradeep/Charm
docker-compose up
```

---

## 📊 Dashboard Features

### Tab 1: 📊 Dashboard
- **User Statistics**: Songs listened, average rating, play count
- **Listening History**: Recent songs with ratings and metadata
- **User Metrics**: Detailed engagement analytics

### Tab 2: 🎵 Recommendations
- **Personalized Suggestions**: Based on similar user preferences
- **Recommendation Scores**: Confidence ratings for each recommendation
- **Smart Filtering**: Excludes already-heard songs

### Tab 3: 📈 Analytics
- **Platform Statistics**: Total users, songs, records
- **Top Users**: Ranked by engagement and play count
- **Trend Analysis**: User behavior patterns

### Tab 4: 🏆 Top Songs
- **Best Rated**: Songs with highest average ratings
- **Most Popular**: Songs with most plays
- **Trending**: Most recently played songs

---

## 🔧 System Architecture

```
┌─────────────────────────────────────┐
│     Web Browser (User Interface)     │
│   http://localhost:8501              │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  Streamlit Frontend (app.py)         │
│  ├─ Dashboard Tab                   │
│  ├─ Recommendations Tab             │
│  ├─ Analytics Tab                   │
│  └─ Top Songs Tab                   │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  Spark Utils (spark_utils.py)       │
│  ├─ get_recommendations()           │
│  ├─ get_top_songs()                 │
│  ├─ get_user_statistics()           │
│  └─ get_dataset_statistics()        │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  PySpark Engine                      │
│  ├─ DataFrame Operations            │
│  ├─ SQL Functions                   │
│  ├─ Window Functions                │
│  └─ RDD Transformations             │
└────────────────┬────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  Data Layer                          │
│  ├─ dataset/songs.csv               │
│  ├─ Index Files                     │
│  └─ Cache Layer                     │
└─────────────────────────────────────┘
                 │
                 ▼
┌─────────────────────────────────────┐
│  Spark Web UI (Monitoring)          │
│  http://localhost:4040              │
│  ├─ Job Monitoring                  │
│  ├─ Task Execution                  │
│  ├─ Stage Metrics                   │
│  └─ Memory Usage                    │
└─────────────────────────────────────┘
```

---

## 📊 Data Processing Pipeline

### 1. Data Loading
```
CSV → Spark DataFrame
↓
Schema Inference
↓
Data Validation
```

### 2. Data Analysis
```
User Statistics
↓
Song Ratings Analysis
↓
Play Count Distribution
```

### 3. Recommendation Generation
```
User Preferences Extraction
↓
Similar Users Identification
↓
Recommendation Scoring
↓
Ranking & Filtering
```

### 4. Result Presentation
```
Convert to Pandas
↓
Format for Display
↓
Stream to Frontend
```

---

## 🤖 Recommendation Engine

### Simple Collaborative Filtering
1. Get user's top-rated songs (rating ≥ 4)
2. Find similar users who rated same songs highly
3. Collect songs from similar users
4. Rank by average rating and popularity
5. Filter out already-heard songs
6. Return top 10 recommendations

### Advanced Algorithms (available in `advanced_recommendations.py`)
- **ALS (Alternating Least Squares)** - Matrix factorization
- **Genre-aware Filtering** - Song similarity
- **Trending Songs** - Recent popularity

---

## 🔌 Spark Configuration

### Local Mode (Default)
```python
SPARK_MASTER = "local[*]"  # Uses all CPU cores
```

### Cluster Mode
```python
SPARK_MASTER = "spark://master-host:7077"
```

### Environment Variables
```bash
export SPARK_HOME=/path/to/spark
export JAVA_HOME=/path/to/java
export PYSPARK_PYTHON=python3
```

---

## 📈 Performance Characteristics

### Dataset Size Handling
- Small (< 10K records): ~2-3 seconds per query
- Medium (10K-100K): ~5-10 seconds per query
- Large (> 100K): ~10-30 seconds per query

### Memory Requirements
- Minimum: 2GB RAM
- Recommended: 4GB+ RAM
- Spark Driver: 2GB (configurable)
- Spark Executor: 2GB (configurable)

### Optimization Techniques
- DataFrame caching
- Partition optimization
- Predicate pushdown
- Adaptive query execution

---

## 🛠 Configuration Options

### Recommendation Settings
```python
MIN_RATING = 4              # Minimum rating threshold
MIN_PLAY_COUNT = 10         # Minimum plays
TOP_RECOMMENDATIONS = 10    # Number to recommend
SIMILARITY_THRESHOLD = 0.5  # Similarity cutoff
```

### Spark Settings
```python
SPARK_DRIVER_MEMORY = "2g"
SPARK_EXECUTOR_MEMORY = "2g"
SPARK_CORES_MAX = 4
```

### UI Settings
```python
STREAMLIT_PORT = 8501
STREAMLIT_HOST = "localhost"
```

---

## 📦 Dependencies

### Core Libraries
- **streamlit** (1.28.1) - Web framework
- **pyspark** (3.5.0) - Distributed computing
- **pandas** (2.0.3) - Data manipulation
- **numpy** (1.24.3) - Numerical computing

### Optional Libraries
- **plotly** (5.17.0) - Advanced visualizations
- **scikit-learn** (1.3.0) - ML utilities
- **seaborn** (0.12.2) - Statistical plots

---

## 🔐 Security Considerations

### Data Privacy
- No personally identifiable information stored
- Only user IDs and preferences tracked
- Data processing stays local or in-cluster

### Access Control
- Basic user ID selection (no authentication)
- Can be extended with OAuth/JWT
- Spark UI accessible locally only

### Data Protection
- HTTPS recommended for production
- Encrypt data at rest (optional)
- Secure Spark cluster communication

---

## 🚨 Troubleshooting

### Common Issues

#### 1. Spark Session Not Initializing
```bash
# Check Java installation
java -version

# Check PySpark installation
python -c "import pyspark; print(pyspark.__version__)"

# Set environment variables
export JAVA_HOME=/path/to/java
export SPARK_HOME=/path/to/spark
```

#### 2. Dataset Not Found
```bash
# Verify file exists
ls -la dataset/songs.csv

# Check file permissions
chmod 644 dataset/songs.csv
```

#### 3. Port Already in Use
```bash
# Change Streamlit port
streamlit run app.py --server.port 8502

# Kill existing process
lsof -i :8501
kill -9 <PID>
```

#### 4. Memory Issues
```bash
# Increase JVM memory
export _JAVA_OPTIONS="-Xmx4g"

# Configure Spark memory
spark.driver.memory = "4g"
spark.executor.memory = "4g"
```

---

## 📊 Monitoring

### Spark Web UI Metrics
- **Jobs**: Track job execution and duration
- **Stages**: Analyze stage performance
- **Tasks**: Monitor individual task execution
- **Executors**: Check resource utilization
- **Storage**: View cached RDD/DataFrame sizes

### Access Points
- Spark UI: `http://localhost:4040`
- Streamlit App: `http://localhost:8501`
- History Server (optional): `http://localhost:18080`

---

## 🔄 Data Flow Example

```
User Selects ID=1
        ↓
app.py receives selection
        ↓
get_user_statistics(spark, df, 1)
        ↓
spark_utils.py:
  df.filter(col("User_ID") == 1)
    .agg(...)
    .collect()
        ↓
PySpark executes:
  ├─ Filter stage
  ├─ Aggregate stage
  ├─ Collect stage
        ↓
Results returned as dict
        ↓
Streamlit displays metrics
        ↓
Spark Web UI shows execution details
```

---

## 🎓 Learning Resources

### Documentation
- Streamlit: https://docs.streamlit.io
- PySpark: https://spark.apache.org/docs/latest/api/python/
- Spark SQL: https://spark.apache.org/docs/latest/sql-guide.html

### Tutorials
- "Getting Started with PySpark"
- "Streamlit Data Apps"
- "Collaborative Filtering Recommender Systems"

---

## 🚀 Future Enhancements

### Planned Features
- [ ] User authentication
- [ ] Advanced ML models (ALS, NMF)
- [ ] Real-time streaming data
- [ ] A/B testing framework
- [ ] Recommendation explainability
- [ ] Genre/Artist-based filtering
- [ ] Social features (friend recommendations)
- [ ] Mobile app interface

### Performance Improvements
- [ ] Distributed training
- [ ] Model caching
- [ ] Incremental learning
- [ ] GPU acceleration

---

## 📝 File Documentation

### app.py
Main Streamlit application with dashboard UI. Contains:
- Page configuration
- Session state management
- Tab-based navigation
- Interactive widgets
- Real-time data updates

### spark_utils.py
Core PySpark data processing functions:
- `get_spark_session()` - Initialize Spark
- `load_dataset()` - Load CSV data
- `get_recommendations()` - Generate recommendations
- `get_top_songs()` - Fetch top songs
- `get_user_statistics()` - User metrics

### config.py
Configuration parameters for the entire system:
- Spark settings
- Web UI URLs
- Data paths
- Recommendation thresholds

### advanced_recommendations.py
Advanced ML algorithms:
- ALS matrix factorization
- Genre-aware recommendations
- Trending song detection

---

## ✅ Checklist for Deployment

- [ ] Python 3.8+ installed
- [ ] Java installed
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Dataset available at `dataset/songs.csv`
- [ ] Configuration reviewed in `config.py`
- [ ] Firewall allows ports 8501 and 4040
- [ ] Adequate disk space available
- [ ] Adequate RAM available (min 2GB)

---

## 📞 Support

For issues:
1. Check troubleshooting section above
2. Review logs in `logs/app.log`
3. Check Spark Web UI for execution details
4. Verify dataset integrity
5. Ensure dependencies are correctly installed

---

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using PySpark and Streamlit**

Last Updated: November 2025
