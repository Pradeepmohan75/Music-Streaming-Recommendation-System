"""
Music Streaming Recommendation System Dashboard
Built with Streamlit and PySpark
"""
import streamlit as st
import pandas as pd
import plotly.express as px
from pyspark.sql.functions import col
from spark_utils import (
    get_spark_session, 
    load_dataset, 
    get_recommendations,
    get_personalized_recommendations,
    get_top_songs,
    get_user_statistics,
    get_top_users,
    get_dataset_statistics,
    get_user_song_data
)
from spark_utils_advanced import (
    get_genre_analytics,
    get_artist_analytics,
    get_rating_distribution,
    get_raw_dataset_sample
)
from config import SPARK_WEB_UI_URL, TOP_RECOMMENDATIONS
import logging
import urllib.request
import urllib.error

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def display_dataset_overview(spark, df):
    """
    Display advanced dataset overview with multiple analytical modules
    """
    # Key Metrics Row
    stats = get_dataset_statistics(spark, df)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Records", stats['total_records'])
    with col2:
        st.metric("Total Users", stats['total_users'])
    with col3:
        st.metric("Total Songs", stats['total_songs'])
    with col4:
        try:
            avg_rating = round(float(stats['statistics'][1]['Rating']), 2)
        except (IndexError, KeyError, TypeError):
            avg_rating = 0.0
        st.metric("Avg Rating", f"{avg_rating:.2f}/5")
    
    st.divider()
    
    # Advanced Analytics Tabs
    analytics_tab1, analytics_tab2, analytics_tab3, analytics_tab4 = st.tabs([
        "🎵 Top Heard Songs",
        "🎸 Genre Analytics",
        "👨‍🎤 Artist Analysis",
        "📋 Raw Data"
    ])
    
    with analytics_tab1:
        st.subheader("🎵 Top Heard Songs")
        top_songs_df = get_top_songs(spark, df, limit=20)
        if top_songs_df is not None:
            top_songs_pd = top_songs_df.toPandas()
            if len(top_songs_pd) > 0:
                # Create a nice display
                for idx, row in top_songs_pd.iterrows():
                    col1, col2, col3, col4 = st.columns([2, 1, 1, 1])
                    with col1:
                        st.markdown(f"**#{idx + 1}. {row['Song_Title']}**")
                    with col2:
                        st.metric("Rating", f"{row['Avg_Rating']:.2f}")
                    with col3:
                        st.metric("Users", int(row['User_Count']))
                    with col4:
                        st.metric("Plays", int(row['Total_Plays']))
            else:
                st.info("No songs found")
        else:
            st.warning("Unable to fetch top songs data")
    
    with analytics_tab2:
        st.subheader("🎸 Genre Analytics")
        genre_data = get_genre_analytics(spark, df)
        if genre_data is not None:
            genre_pd = genre_data.toPandas()
            if len(genre_pd) > 0:
                st.dataframe(genre_pd, use_container_width=True, hide_index=True)
                
                # Visualizations
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("#### Play Count by Genre")
                    chart_data = genre_pd.set_index('Genre')['Total_Plays']
                    st.bar_chart(chart_data)
                with col2:
                    st.markdown("#### Genre Distribution")
                    pie_data = genre_pd[['Genre', 'Total_Plays']].head(10)
                    fig = px.pie(pie_data, values='Total_Plays', names='Genre', 
                                title='Genre Distribution by Play Count')
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No genre data available")
        else:
            st.info("Genre data not available in dataset")
    
    with analytics_tab3:
        st.subheader("👨‍🎤 Artist Analysis")
        artist_data = get_artist_analytics(spark, df)
        if artist_data is not None:
            artist_pd = artist_data.toPandas()
            if len(artist_pd) > 0:
                st.dataframe(artist_pd, use_container_width=True, hide_index=True)
                
                # Visualizations
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("#### Play Count by Artist")
                    chart_data = artist_pd.set_index('Song_Artist')['Total_Plays'].head(10)
                    st.bar_chart(chart_data)
                with col2:
                    st.markdown("#### Artist Distribution")
                    pie_data = artist_pd[['Song_Artist', 'Total_Plays']].head(10)
                    fig = px.pie(pie_data, values='Total_Plays', names='Song_Artist', 
                                title='Top 10 Artists by Play Count')
                    st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No artist data available")
        else:
            st.info("Artist data not available in dataset")
    
    with analytics_tab4:
        st.subheader("📋 Raw Dataset")
        
        # Get available users, genres, and artists for filtering
        try:
            available_users = sorted([row.User_ID for row in df.select("User_ID").distinct().collect()])
            available_genres = sorted([row.Genre for row in df.select("Genre").distinct().collect()]) if "Genre" in df.columns else []
            available_artists = sorted([row.Song_Artist for row in df.select("Song_Artist").distinct().collect()]) if "Song_Artist" in df.columns else []
        except Exception as e:
            logger.warning(f"Could not fetch filter options: {e}")
            available_users = []
            available_genres = []
            available_artists = []
        
        # Filter controls
        col1, col2, col3 = st.columns([1, 1, 1])
        
        with col1:
            selected_user_id = st.selectbox(
                "Select User ID",
                options=[None] + available_users,
                format_func=lambda x: "All Users" if x is None else str(x),
                key="raw_user_filter"
            )
        
        with col2:
            selected_genre = st.selectbox(
                "Select Genre",
                options=[None] + available_genres,
                format_func=lambda x: "All Genres" if x is None else str(x),
                key="raw_genre_filter"
            )
        
        with col3:
            selected_artist = st.selectbox(
                "Select Song Artist",
                options=[None] + available_artists,
                format_func=lambda x: "All Artists" if x is None else str(x),
                key="raw_artist_filter"
            )
        
        col4, col5 = st.columns([1, 1])
        
        with col4:
            min_rating = st.slider("Min Rating", min_value=1, max_value=5, value=1, key="raw_rating_filter")
        
        with col5:
            num_rows = st.number_input("Number of rows", min_value=10, max_value=1000, value=100, step=10, key="raw_rows_filter")
        
        # Build filters dictionary
        filters = {}
        if selected_user_id is not None:
            filters["User_ID"] = selected_user_id
        if selected_genre is not None:
            filters["Genre"] = selected_genre
        if selected_artist is not None:
            filters["Song_Artist"] = selected_artist
        if min_rating > 1:
            filters["Rating"] = min_rating
        
        # Get raw data with filters
        if filters:
            raw_data = get_raw_dataset_sample(spark, df, limit=num_rows, filters=filters)
        else:
            raw_data = get_raw_dataset_sample(spark, df, limit=num_rows)
        
        if raw_data is not None:
            raw_pd = raw_data.toPandas()
            if len(raw_pd) > 0:
                st.write(f"Showing {len(raw_pd)} of {num_rows} rows")
                st.dataframe(raw_pd, use_container_width=True, hide_index=True)
            else:
                filter_text = ", ".join([f"{k}={v}" for k, v in filters.items()]) if filters else "no filters"
                st.info(f"No data found with filters: {filter_text}")
        else:
            st.warning("Unable to fetch raw data")


def get_spark_ui_url(spark):
    """
    Get the actual Spark UI URL from the spark context
    """
    try:
        if spark:
            ui_url = spark.sparkContext.uiWebUrl
            if ui_url:
                return ui_url
    except Exception as e:
        logger.error(f"Error getting Spark UI URL: {e}")
    
    # Fallback: try to detect which port is available (4040 or 4041)
    for port in [4040, 4041]:
        try:
            response = urllib.request.urlopen(f"http://localhost:{port}", timeout=2)
            return f"http://localhost:{port}"
        except (urllib.error.URLError, urllib.error.HTTPError):
            continue
    
    return SPARK_WEB_UI_URL  # Default fallback

# Page Configuration
st.set_page_config(
    page_title="Music Streaming Recommendation System",
    page_icon="🎵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main {
        padding: 0rem 0rem;
    }
    .recommendation-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .stat-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize Session State
if 'spark' not in st.session_state:
    st.session_state.spark = None
if 'df' not in st.session_state:
    st.session_state.df = None
if 'initialized' not in st.session_state:
    st.session_state.initialized = False


@st.cache_resource
def initialize_spark():
    """Initialize Spark Session and load data (cached)"""
    try:
        spark = get_spark_session()
        df = load_dataset(spark)
        return spark, df
    except Exception as e:
        logger.error(f"Initialization error: {e}")
        st.error(f"❌ Error initializing Spark: {e}")
        return None, None


def main():
    # Auto-initialize Spark on app load
    if not st.session_state.initialized:
        with st.spinner("Connecting to Spark..."):
            spark, df = initialize_spark()
            if spark is not None and df is not None:
                st.session_state.spark = spark
                st.session_state.df = df
                st.session_state.initialized = True
    
    # Sidebar with Custom Design (Matching Reference Image)
    with st.sidebar:
        # Logo and Title
        st.markdown("""
            <div style="text-align: left; margin-bottom: 30px; margin-top: -10px;">
                <span style="font-size: 24px;">🎵</span>
                <h3 style="display: inline; margin-left: 10px; margin-top: 0;">Music<br>Recommender</h3>
            </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Spark Web UI Section
        st.markdown("""
            <div style="margin-bottom: 20px;">
                <div style="color: #888; font-size: 13px; font-weight: 600; margin-bottom: 8px;">🌐 Spark Web UI</div>
        """, unsafe_allow_html=True)
        
        if st.session_state.initialized:
            st.markdown("""
                <div style="background-color: #d4f4dd; border-left: 4px solid #28a745; padding: 8px 12px; border-radius: 3px; margin-bottom: 10px;">
                    <div style="color: #155724; font-size: 12px; font-weight: 600;">✓ Spark Connected</div>
                </div>
            """, unsafe_allow_html=True)
            
            # Get the actual Spark UI URL
            spark_ui_url = get_spark_ui_url(st.session_state.spark)
            
            st.markdown(f"""
                <a href="{spark_ui_url}" target="_blank" style="text-decoration: none; color: #1f77e6;">
                    🔗 <span style="font-weight: 600;">Open Spark Web UI</span>
                </a>
            """, unsafe_allow_html=True)
            
            # Extract port from URL
            port = spark_ui_url.split(":")[-1] if ":" in spark_ui_url else "4040"
            st.caption(f"Running at {spark_ui_url}")
        else:
            st.warning("Connecting to Spark...")
        
        st.markdown("</div>", unsafe_allow_html=True)
        
        st.divider()
        
        # System Status Section
        st.markdown("""
            <div style="margin-bottom: 20px;">
                <div style="color: #333; font-size: 13px; font-weight: 600; margin-bottom: 15px;">System Status:</div>
        """, unsafe_allow_html=True)
        
        col1, col2 = st.columns(2)
        
        with col1:
            if st.session_state.initialized:
                spark_ui_url = get_spark_ui_url(st.session_state.spark)
                port = spark_ui_url.split(":")[-1] if ":" in spark_ui_url else "4040"
                st.markdown(f"""
                    <div style="background-color: #f5f5f5; padding: 12px; border-radius: 4px; text-align: center;">
                        <div style="color: #333; font-size: 11px; font-weight: 600; margin-bottom: 6px;">Spark</div>
                        <div style="color: #28a745; font-size: 22px; font-weight: bold; margin-bottom: 4px;">✓</div>
                        <div style="color: #28a745; font-size: 11px; font-weight: bold;">{port}</div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                    <div style="background-color: #f5f5f5; padding: 12px; border-radius: 4px; text-align: center;">
                        <div style="color: #333; font-size: 11px; font-weight: 600; margin-bottom: 6px;">Spark</div>
                        <div style="color: #ccc; font-size: 22px; font-weight: bold; margin-bottom: 4px;">✗</div>
                        <div style="color: #999; font-size: 11px; font-weight: bold;">offline</div>
                    </div>
                """, unsafe_allow_html=True)
        
        with col2:
            st.markdown("""
                <div style="background-color: #f5f5f5; padding: 12px; border-radius: 4px; text-align: center;">
                    <div style="color: #333; font-size: 11px; font-weight: 600; margin-bottom: 6px;">Streamlit</div>
                    <div style="color: #28a745; font-size: 22px; font-weight: bold; margin-bottom: 4px;">✓</div>
                    <div style="color: #28a745; font-size: 11px; font-weight: bold;">8501</div>
                </div>
            """, unsafe_allow_html=True)
        
        st.markdown("</div>", unsafe_allow_html=True)
    
    # Main Header
    st.markdown("""
        <div style="text-align: center; padding: 20px;">
            <h1>🎵 Music Streaming Recommendation System</h1>
            <p style="color: #888;">Personalized analytics and recommendations based on your listening preferences</p>
        </div>
    """, unsafe_allow_html=True)
    
    # Main Content
    if st.session_state.initialized:
        try:
            # Get available users
            user_ids = [row.User_ID for row in st.session_state.df.select("User_ID").distinct().collect()]
            user_ids.sort()
            
            # Check if user is selected (using a default None value)
            if 'selected_user' not in st.session_state:
                st.session_state.selected_user = None
            
            # ========== SECTION 1: DATASET OVERVIEW ==========
            st.divider()
            st.markdown("""
                <div style="text-align: center; padding: 20px 0;">
                    <h2 style="color: #333; margin: 0;">📊 Dataset Overview</h2>
                    <p style="color: #666; margin: 5px 0 0 0;">Global analytics and statistics</p>
                </div>
            """, unsafe_allow_html=True)
            
            display_dataset_overview(st.session_state.spark, st.session_state.df)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # ========== SECTION 2: USER MODULE ==========
            st.divider()
            st.markdown("""
                <div style="text-align: center; padding: 20px 0;">
                    <h2 style="color: #333; margin: 0;">👥 User Analytics</h2>
                    <p style="color: #666; margin: 5px 0 0 0;">Personalized user insights and recommendations</p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Show centered user selection if not selected
            if st.session_state.selected_user is None:
                # Centered user selection area
                col1, col2, col3 = st.columns([1, 2, 1])
                
                with col2:
                    st.markdown("""
                        <div style="color: #333; font-size: 13px; font-weight: 600; margin-bottom: 8px;">👤 Select Your User ID</div>
                    """, unsafe_allow_html=True)
                    
                    selected_user = st.selectbox(
                        "User ID",
                        options=[None] + user_ids,
                        format_func=lambda x: "-- Choose a User --" if x is None else str(x),
                        label_visibility="collapsed"
                    )
                    
                    if selected_user is not None:
                        st.session_state.selected_user = selected_user
                        st.rerun()
                    
                    st.markdown("""
                        <div style="text-align: center; padding: 40px 20px;">
                            <div style="font-size: 48px; margin-bottom: 20px;">👤</div>
                            <h3 style="color: #333; margin-bottom: 10px;">No User Selected</h3>
                            <p style="color: #666; margin-bottom: 30px;">Please select a user ID to view personalized recommendations</p>
                        </div>
                    """, unsafe_allow_html=True)
            
            else:
                # User is selected - show USER MODULE on new page
                user_id = st.session_state.selected_user
                
                # Filter dataset to ONLY this user's data
                user_filtered_df = st.session_state.df.filter(col("User_ID") == user_id)
                
                # Back button and user info header
                col1, col2 = st.columns([4, 1])
                with col1:
                    st.markdown(f"""
                        <div style="padding: 15px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 8px; color: white;">
                            <h2 style="margin: 0; color: white;">👤 User ID: {user_id}</h2>
                            <p style="margin: 5px 0 0 0; font-size: 14px;">Personalized Analytics & Insights</p>
                        </div>
                    """, unsafe_allow_html=True)
                with col2:
                    if st.button("← Back", key="back_to_selection"):
                        st.session_state.selected_user = None
                        st.rerun()
                
                st.markdown("<br>", unsafe_allow_html=True)
                
                # NEW TAB STRUCTURE FOR USER MODULE
                tab1, tab2, tab3, tab4, tab5 = st.tabs([
                    "📋 Your Data", 
                    "🎵 Song Recommendations", 
                    "🎸 Genre Stats", 
                    "🎤 Your Artist",
                    "🎬 Raw Data"
                ])
                
                # TAB 1: YOUR DATA (Filtered Dataset for User)
                with tab1:
                    st.subheader("📋 Your Data")
                    user_data = user_filtered_df.toPandas()
                    
                    col1, col2, col3, col4 = st.columns(4)
                    with col1:
                        st.metric("Songs Listened", len(user_data))
                    with col2:
                        avg_rating = user_data['Rating'].mean()
                        st.metric("Avg Rating", f"{avg_rating:.2f}/5")
                    with col3:
                        total_plays = user_data['Play_Count'].sum()
                        st.metric("Total Plays", int(total_plays))
                    with col4:
                        genres = user_data['Genre'].nunique()
                        st.metric("Genres", genres)
                    
                    st.divider()
                    st.markdown("#### All Your Listening Data")
                    st.dataframe(
                        user_data[['Song_Title', 'Song_Artist', 'Genre', 'Play_Count', 'Rating', 'Timestamp']],
                        use_container_width=True,
                        hide_index=True
                    )
                
                # TAB 2: SONG RECOMMENDATIONS
                with tab2:
                    st.subheader("🎵 Song Recommendations for You")
                    st.markdown("*Based on your favorite artists and genres*")
                    
                    with st.spinner(f"Generating recommendations based on your preferences..."):
                        recommendations = get_personalized_recommendations(
                            st.session_state.spark, 
                            user_filtered_df, 
                            user_id, 
                            limit=TOP_RECOMMENDATIONS
                        )
                    
                    if recommendations is not None:
                        rec_pd = recommendations.toPandas()
                        
                        if len(rec_pd) > 0:
                            st.success(f"✅ Found {len(rec_pd)} recommended songs based on your favorite artists and genres!")
                            
                            for idx, row in rec_pd.iterrows():
                                col1, col2, col3 = st.columns([3, 1, 1])
                                with col1:
                                    st.markdown(f"### 🎶 {row['Song_Title']}")
                                with col2:
                                    st.metric("Rating", f"{row['Avg_Rating']:.2f}")
                                with col3:
                                    st.metric("Plays", int(row['Total_Plays']))
                        else:
                            st.warning("⚠️ No recommendations found")
                    else:
                        st.error("❌ Could not generate recommendations")
                
                # TAB 3: GENRE STATS
                with tab3:
                    st.subheader("🎸 Your Genre Statistics")
                    user_data = user_filtered_df.toPandas()
                    
                    if len(user_data) > 0:
                        # Group by genre and aggregate
                        genre_stats = user_data.groupby('Genre').agg({
                            'Play_Count': 'sum',
                            'Rating': 'mean',
                            'Song_Title': 'count'
                        }).rename(columns={
                            'Play_Count': 'Total_Plays',
                            'Rating': 'Avg_Rating',
                            'Song_Title': 'Song_Count'
                        }).sort_values('Total_Plays', ascending=False).reset_index()
                        
                        # Display genre statistics table and charts
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown("#### Genre Statistics")
                            st.dataframe(
                                genre_stats,
                                use_container_width=True,
                                hide_index=True,
                                column_config={
                                    "Genre": st.column_config.TextColumn("Genre"),
                                    "Total_Plays": st.column_config.NumberColumn("Total Plays"),
                                    "Song_Count": st.column_config.NumberColumn("Songs"),
                                    "Avg_Rating": st.column_config.NumberColumn("Avg Rating", format="%.2f")
                                }
                            )
                        
                        with col2:
                            st.markdown("#### Genre Distribution")
                            fig = px.pie(genre_stats, values='Total_Plays', names='Genre',
                                       title='Your Genre Preferences by Play Count')
                            st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No genre data available yet")
                
                # TAB 4: YOUR ARTIST
                with tab4:
                    st.subheader("🎤 Your Artist Preferences")
                    user_data = user_filtered_df.toPandas()
                    
                    if len(user_data) > 0:
                        # Group by artist and aggregate
                        artist_stats = user_data.groupby('Song_Artist').agg({
                            'Play_Count': 'sum',
                            'Rating': 'mean',
                            'Song_Title': 'count'
                        }).rename(columns={
                            'Play_Count': 'Total_Plays',
                            'Rating': 'Avg_Rating',
                            'Song_Title': 'Song_Count'
                        }).sort_values('Total_Plays', ascending=False).reset_index()
                        
                        # Display artist statistics table and charts
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.markdown("#### Artist Statistics")
                            st.dataframe(
                                artist_stats.head(15),
                                use_container_width=True,
                                hide_index=True,
                                column_config={
                                    "Song_Artist": st.column_config.TextColumn("Artist"),
                                    "Total_Plays": st.column_config.NumberColumn("Total Plays"),
                                    "Song_Count": st.column_config.NumberColumn("Songs"),
                                    "Avg_Rating": st.column_config.NumberColumn("Avg Rating", format="%.2f")
                                }
                            )
                        
                        with col2:
                            st.markdown("#### Artist Distribution")
                            fig = px.pie(artist_stats.head(10), values='Total_Plays', names='Song_Artist',
                                       title='Your Top Artists by Play Count')
                            st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No artist data available yet")
                
                # TAB 5: RAW DATA
                with tab5:
                    st.subheader("🎬 Raw Data - Your Complete Listening History")
                    user_data = user_filtered_df.toPandas()
                    
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        selected_genre = st.multiselect(
                            "Filter by Genre",
                            options=sorted(user_data['Genre'].unique()),
                            default=sorted(user_data['Genre'].unique())
                        )
                    with col2:
                        selected_artist = st.multiselect(
                            "Filter by Artist",
                            options=sorted(user_data['Song_Artist'].unique()),
                            default=sorted(user_data['Song_Artist'].unique())
                        )
                    with col3:
                        min_rating = st.slider("Min Rating", 1, 5, 1)
                    
                    # Apply filters
                    filtered_data = user_data[
                        (user_data['Genre'].isin(selected_genre)) &
                        (user_data['Song_Artist'].isin(selected_artist)) &
                        (user_data['Rating'] >= min_rating)
                    ]
                    
                    st.markdown(f"#### Found {len(filtered_data)} songs")
                    st.dataframe(
                        filtered_data[['Song_Title', 'Song_Artist', 'Genre', 'Play_Count', 'Rating', 'Timestamp']],
                        use_container_width=True,
                        hide_index=True
                    )
        
        except Exception as e:
            st.error(f"❌ Error: {e}")
            logger.error(f"Dashboard error: {e}")
    else:
        st.info("👈 Click the 'Initialize System' button in the sidebar to start")


if __name__ == "__main__":
    main()
