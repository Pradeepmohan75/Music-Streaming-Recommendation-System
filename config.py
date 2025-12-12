# Spark Configuration
SPARK_MASTER = "local[*]"  # Local mode using all available cores
SPARK_APP_NAME = "MusicRecommenderApp"
SPARK_UI_PORT = 4040  # Spark Web UI port (will fallback to 4041 if 4040 is in use)

# Spark Web UI Configuration
SPARK_WEB_UI_URL = "http://localhost:4040"  # Default Spark UI port (auto-detects 4041 if needed)
SPARK_HISTORY_SERVER_URL = "http://localhost:18080"  # History Server (optional)

# Dataset Configuration
DATASET_PATH = "dataset/songs.csv"

# Recommendation Configuration
MIN_RATING = 4  # Minimum rating to consider for recommendations
MIN_PLAY_COUNT = 10  # Minimum play count
TOP_RECOMMENDATIONS = 10
TOP_USERS = 5
