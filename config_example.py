"""
Example Configuration File - Reference for Custom Settings
Copy values to config.py to customize your deployment
"""

# ==================== SPARK CONFIGURATION ====================

# Spark Master URL
# - For local mode: "local[*]" (uses all cores)
# - For cluster: "spark://hostname:7077"
SPARK_MASTER = "local[*]"

# Application name (appears in Spark UI)
SPARK_APP_NAME = "MusicRecommenderApp"

# Memory allocation (adjust based on your system)
SPARK_DRIVER_MEMORY = "2g"
SPARK_EXECUTOR_MEMORY = "2g"
SPARK_CORES_MAX = 4

# ==================== WEB UI CONFIGURATION ====================

# Spark Web UI URL (for monitoring jobs)
SPARK_WEB_UI_URL = "http://localhost:4040"

# Spark History Server URL (for job history)
SPARK_HISTORY_SERVER_URL = "http://localhost:18080"

# Streamlit configuration
STREAMLIT_PORT = 8501
STREAMLIT_HOST = "localhost"

# ==================== DATA CONFIGURATION ====================

# Path to dataset
DATASET_PATH = "dataset/songs.csv"

# CSV parsing options
CSV_HEADER = True
CSV_INFER_SCHEMA = True
CSV_ENCODING = "utf-8"

# ==================== RECOMMENDATION ENGINE ====================

# Minimum rating to consider for recommendations
MIN_RATING = 4

# Minimum play count for a song to be considered
MIN_PLAY_COUNT = 10

# Number of songs to recommend
TOP_RECOMMENDATIONS = 10

# Number of top users to display
TOP_USERS = 5

# Collaboration filtering threshold
SIMILARITY_THRESHOLD = 0.5

# ==================== ALGORITHM CONFIGURATION ====================

# ALS (Alternating Least Squares) parameters
ALS_MAX_ITERATIONS = 10
ALS_REG_PARAM = 0.01
ALS_RANK = 10

# Train-test split ratio
TRAIN_TEST_SPLIT = 0.8

# ==================== LOGGING CONFIGURATION ====================

# Log level: DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL = "INFO"

# Log file path
LOG_FILE = "logs/app.log"

# ==================== ADVANCED OPTIONS ====================

# Enable caching
ENABLE_CACHING = True

# Cache TTL in seconds
CACHE_TTL = 3600

# Maximum partition count
MAX_PARTITIONS = 200

# Enable adaptive query execution
ENABLE_AQE = True

# ==================== EXAMPLE: CUSTOM SPARK SESSION ====================

SPARK_CONFIG = {
    "spark.app.name": SPARK_APP_NAME,
    "spark.master": SPARK_MASTER,
    "spark.driver.memory": SPARK_DRIVER_MEMORY,
    "spark.executor.memory": SPARK_EXECUTOR_MEMORY,
    "spark.sql.adaptive.enabled": ENABLE_AQE,
    "spark.sql.adaptive.coalescePartitions.enabled": True,
    "spark.sql.adaptive.skewJoin.enabled": True,
}
