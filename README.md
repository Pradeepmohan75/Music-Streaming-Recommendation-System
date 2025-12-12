# 🎵 Music Streaming Recommendation System

A personalized music recommendation dashboard built with **PySpark** and **Streamlit**, connected with Spark Web UI for real-time monitoring.

## Features

✅ **Personalized Recommendations** - Get song recommendations based on similar users' preferences  
✅ **User Analytics** - View detailed listening statistics and history  
✅ **Top Songs** - Discover the highest-rated songs on the platform  
✅ **Platform Analytics** - Comprehensive statistics about all users and songs  
✅ **Spark Integration** - Connected to Spark Web UI for real-time monitoring  
✅ **Interactive Dashboard** - Beautiful Streamlit interface with multiple tabs  

## Project Structure

```
Charm/
├── dataset/
│   └── songs.csv              # Music dataset with user listening data
├── app.py                      # Main Streamlit application
├── spark_utils.py              # PySpark utilities and data processing
├── config.py                   # Configuration settings
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## Dataset Schema

The `songs.csv` file contains:
- **User_ID**: Unique identifier for each user
- **Song_Title**: Name of the song
- **Play_Count**: Number of times the song was played
- **Rating**: User's rating (1-5 scale)
- **Timestamp**: When the song was played

## Installation & Setup

### 1. Install Dependencies

```bash
# Navigate to project directory
cd /home/pradeep/Charm

# Install required Python packages
pip install -r requirements.txt
```

### 2. Verify PySpark Installation

```bash
python -c "import pyspark; print(pyspark.__version__)"
```

### 3. Start Spark (if using cluster mode)

For local Spark cluster:
```bash
# Start Spark Master (in separate terminal)
$SPARK_HOME/sbin/start-master.sh

# Start Spark Worker (in separate terminal)
$SPARK_HOME/sbin/start-worker.sh spark://localhost:7077
```

Or for local mode (no cluster needed), the app will use local mode by default.

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

## Usage

### Initialize System
1. Click the **"🚀 Initialize System"** button in the left sidebar
2. Wait for the Spark Session to initialize and dataset to load

### Select User
1. Choose a **User ID** from the dropdown in the sidebar
2. The system will display personalized analytics

### Explore Tabs

**📊 Dashboard Tab**
- View user statistics (songs listened, average rating, play count)
- See recent listening history
- Get insights into listening preferences

**🎵 Recommendations Tab**
- View personalized song recommendations
- Recommendations are based on similar users' preferences
- Includes rating and recommendation count

**📈 Analytics Tab**
- Platform-wide statistics (total users, songs, records)
- Top users by play count
- Average platform ratings

**🏆 Top Songs Tab**
- Discover most popular and highest-rated songs
- See play counts and user engagement
- Find trending music on the platform

## Configuration

Edit `config.py` to customize:

```python
SPARK_MASTER = "spark://localhost:7077"  # Spark cluster address
SPARK_WEB_UI_URL = "http://localhost:4040"  # Spark UI URL
MIN_RATING = 4  # Minimum rating for recommendations
TOP_RECOMMENDATIONS = 10  # Number of recommendations to show
```

## Accessing Spark Web UI

Once the application is running:
1. Click the **🌐 "Open Spark Web UI"** link in the sidebar
2. Or manually navigate to: `http://localhost:4040`

From the Spark Web UI, you can monitor:
- Active jobs and stages
- Task execution details
- Memory usage
- RDD sizes
- Executor information

## Recommendation Algorithm

The system uses **collaborative filtering**:

1. Identifies user's highly-rated songs (rating ≥ 4)
2. Finds similar users who also rated these songs highly
3. Recommends songs those similar users enjoyed
4. Ranks recommendations by average rating and popularity

## Performance Tips

- The application caches the Spark DataFrame in session state for faster interactions
- Initial data load may take time depending on dataset size
- Recommendations are computed on-demand for selected users

## Troubleshooting

### Error: "Java not found"
- Ensure Java is installed: `java -version`
- Set `JAVA_HOME` environment variable

### Error: "Spark not found"
- Install PySpark: `pip install pyspark`
- Or set `SPARK_HOME` environment variable

### Port Already in Use
- Change Spark UI port in `config.py`
- Or kill existing Spark process: `pkill -f spark`

### Slow Performance
- Reduce dataset size for testing
- Use Spark local mode (default) instead of cluster mode
- Check available system memory

## Dependencies

- **streamlit** (1.28.1) - Web dashboard framework
- **pyspark** (3.5.0) - Distributed data processing
- **pandas** (2.0.3) - Data manipulation
- **numpy** (1.24.3) - Numerical computing
- **plotly** (5.17.0) - Interactive visualizations
- **scikit-learn** (1.3.0) - Machine learning utilities

## Technical Details

### PySpark Operations Used

- **DataFrame API** - For data loading and filtering
- **SQL Functions** - For aggregations and analytics
- **RDD Operations** - For distributed computing
- **Catalyst Optimizer** - Automatic query optimization

### Streamlit Features

- Session State management
- Caching and memoization
- Interactive widgets (selectbox, buttons, tabs)
- Real-time updates
- Custom CSS styling

## Future Enhancements

- Advanced collaborative filtering (Matrix Factorization)
- User similarity visualization
- Genre-based recommendations
- Time-series trending analysis
- User clustering and segmentation
- More sophisticated ML models (ALS algorithm)

## License

This project is open source and available under the MIT License.

## Support

For issues or questions, please refer to the documentation in the code comments.

---

Built with ❤️ using PySpark and Streamlit
