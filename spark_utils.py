"""
Spark utilities for data processing
"""
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, count, avg, max as spark_max, min as spark_min, sum
from config import SPARK_APP_NAME, DATASET_PATH
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_spark_session():
    """
    Create or get Spark Session with Web UI enabled
    """
    try:
        spark = SparkSession.builder \
            .appName(SPARK_APP_NAME) \
            .master("local[*]") \
            .config("spark.driver.host", "127.0.0.1") \
            .config("spark.driver.port", "0") \
            .config("spark.blockManager.port", "0") \
            .config("spark.executor.heartbeatInterval", "20s") \
            .config("spark.network.timeout", "120s") \
            .config("spark.sql.adaptive.enabled", "true") \
            .config("spark.driver.bindAddress", "127.0.0.1") \
            .config("spark.ui.enabled", "true") \
            .config("spark.ui.port", "4040") \
            .getOrCreate()
        
        logger.info("Spark Session created successfully")
        logger.info(f"Spark UI available at: {spark.sparkContext.uiWebUrl}")
        return spark
    except Exception as e:
        logger.error(f"Error creating Spark session: {e}")
        raise


def load_dataset(spark):
    """
    Load songs dataset from CSV
    """
    try:
        df = spark.read \
            .option("header", "true") \
            .option("inferSchema", "true") \
            .csv(DATASET_PATH)
        
        logger.info(f"Dataset loaded successfully with {df.count()} records")
        return df
    except Exception as e:
        logger.error(f"Error loading dataset: {e}")
        raise


def get_dataset_statistics(spark, df):
    """
    Get basic statistics about the dataset
    """
    try:
        total_records = df.count()
        total_users = df.select("User_ID").distinct().count()
        total_songs = df.select("Song_Title").distinct().count()
        
        stats = df.select(
            col("Play_Count"),
            col("Rating")
        ).describe().collect()
        
        return {
            "total_records": total_records,
            "total_users": total_users,
            "total_songs": total_songs,
            "statistics": stats
        }
    except Exception as e:
        logger.error(f"Error calculating statistics: {e}")
        raise


def get_user_song_data(spark, df, user_id):
    """
    Get songs listened by a specific user
    """
    try:
        user_data = df.filter(col("User_ID") == user_id) \
            .orderBy(col("Rating").desc(), col("Play_Count").desc())
        
        return user_data
    except Exception as e:
        logger.error(f"Error getting user song data: {e}")
        raise


def get_top_songs(spark, df, limit=10):
    """
    Get top rated songs based on rating and play count
    """
    try:
        from pyspark.sql.window import Window
        from pyspark.sql.functions import row_number
        
        top_songs = df.groupBy("Song_Title") \
            .agg(
                avg("Rating").alias("Avg_Rating"),
                count("User_ID").alias("User_Count"),
                count("Song_Title").alias("Total_Plays")
            ) \
            .filter(col("Avg_Rating") >= 3.5) \
            .orderBy(col("Avg_Rating").desc(), col("Total_Plays").desc()) \
            .limit(limit)
        
        return top_songs
    except Exception as e:
        logger.error(f"Error getting top songs: {e}")
        raise


def get_recommendations(spark, df, user_id, limit=10):
    """
    Get song recommendations for a user based on similar users' preferences
    """
    try:
        from pyspark.sql.functions import col
        
        # Get the target user's rated songs and their average rating
        user_rated_songs = df.filter(col("User_ID") == user_id) \
            .select("Song_Title", "Rating") \
            .collect()
        
        user_liked_songs = set([row.Song_Title for row in user_rated_songs if row.Rating >= 4])
        
        # Find similar users (users who liked similar songs)
        similar_users = df.filter(
            (col("User_ID") != user_id) & 
            (col("Song_Title").isin(list(user_liked_songs))) &
            (col("Rating") >= 4)
        ).select("User_ID").distinct()
        
        # Get recommendations from similar users
        recommendations = df.filter(
            (col("User_ID").isin([row.User_ID for row in similar_users.collect()])) &
            (~col("Song_Title").isin(list(user_liked_songs))) &
            (col("Rating") >= 4)
        ).groupBy("Song_Title") \
            .agg(
                avg("Rating").alias("Avg_Rating"),
                count("User_ID").alias("Recommendation_Count")
            ) \
            .orderBy(col("Avg_Rating").desc(), col("Recommendation_Count").desc()) \
            .limit(limit)
        
        return recommendations
    except Exception as e:
        logger.error(f"Error generating recommendations: {e}")
        raise


def get_user_statistics(spark, df, user_id):
    """
    Get statistics for a specific user
    """
    try:
        from pyspark.sql.functions import coalesce, lit
        
        user_data = df.filter(col("User_ID") == user_id)
        
        user_stats = user_data.agg(
            coalesce(count("Song_Title"), lit(0)).alias("Songs_Listened"),
            coalesce(avg("Rating"), lit(0.0)).alias("Avg_Rating"),
            coalesce(spark_max("Rating"), lit(0)).alias("Max_Rating"),
            coalesce(spark_min("Rating"), lit(0)).alias("Min_Rating"),
            coalesce(sum("Play_Count"), lit(0)).alias("Total_Plays")
        ).collect()[0]
        
        songs_listened = user_stats.Songs_Listened
        avg_rating = user_stats.Avg_Rating
        max_rating = user_stats.Max_Rating
        min_rating = user_stats.Min_Rating
        total_plays = user_stats.Total_Plays
        
        return {
            "songs_listened": int(songs_listened) if songs_listened is not None else 0,
            "avg_rating": round(float(avg_rating), 2) if avg_rating is not None else 0.0,
            "max_rating": int(max_rating) if max_rating is not None else 0,
            "min_rating": int(min_rating) if min_rating is not None else 0,
            "total_plays": int(total_plays) if total_plays is not None else 0
        }
    except Exception as e:
        logger.error(f"Error getting user statistics: {e}")
        return {
            "songs_listened": 0,
            "avg_rating": 0.0,
            "max_rating": 0,
            "min_rating": 0,
            "total_plays": 0
        }


def get_top_users(spark, df, limit=5):
    """
    Get top users by total plays and average rating
    """
    try:
        from pyspark.sql.functions import coalesce, lit
        
        top_users = df.groupBy("User_ID") \
            .agg(
                coalesce(count("Song_Title"), lit(0)).alias("Songs_Listened"),
                coalesce(avg("Rating"), lit(0.0)).alias("Avg_Rating"),
                coalesce(sum("Play_Count"), lit(0)).alias("Total_Plays")
            ) \
            .orderBy(col("Total_Plays").desc()) \
            .limit(limit)
        
        return top_users
    except Exception as e:
        logger.error(f"Error getting top users: {e}")
        return None


def get_personalized_recommendations(spark, df, user_id, limit=10):
    """
    Get song recommendations based on user's favorite artists and genres
    Recommends songs from the user's favorite artists and genres that they haven't listened to
    If no new songs found, returns songs they've already listened to (most played)
    """
    try:
        from pyspark.sql.functions import col, lit
        
        # Get user's listening history
        user_songs = df.filter(col("User_ID") == user_id)
        
        # Get user's favorite artists (most listened)
        favorite_artists = user_songs.groupBy("Song_Artist") \
            .agg(sum("Play_Count").alias("Total_Plays")) \
            .orderBy(col("Total_Plays").desc()) \
            .limit(5) \
            .select("Song_Artist") \
            .collect()
        
        favorite_artist_list = [row.Song_Artist for row in favorite_artists]
        
        # Get user's favorite genres (most listened)
        favorite_genres = user_songs.groupBy("Genre") \
            .agg(sum("Play_Count").alias("Total_Plays")) \
            .orderBy(col("Total_Plays").desc()) \
            .limit(5) \
            .select("Genre") \
            .collect()
        
        favorite_genre_list = [row.Genre for row in favorite_genres]
        
        # Get songs already listened by user
        user_listened_songs = set([row.Song_Title for row in user_songs.select("Song_Title").collect()])
        
        # PRIORITY 1: Get unheard songs from favorite artists and genres
        unheard_recommendations = df.filter(
            (~col("Song_Title").isin(list(user_listened_songs))) &  # Not listened yet
            (
                (col("Song_Artist").isin(favorite_artist_list)) |  # From favorite artists
                (col("Genre").isin(favorite_genre_list))  # From favorite genres
            )
        ).groupBy("Song_Title") \
            .agg(
                avg("Rating").alias("Avg_Rating"),
                count("User_ID").alias("Recommendation_Count"),
                sum("Play_Count").alias("Total_Plays")
            ) \
            .orderBy(col("Total_Plays").desc(), col("Avg_Rating").desc(), col("Recommendation_Count").desc())
        
        unheard_count = unheard_recommendations.count()
        
        # PRIORITY 2: Get user's already heard songs (most played)
        heard_recommendations = df.filter(
            (col("User_ID") == user_id) &  # User's own songs
            (
                (col("Song_Artist").isin(favorite_artist_list)) |  # From favorite artists
                (col("Genre").isin(favorite_genre_list))  # From favorite genres
            )
        ).groupBy("Song_Title") \
            .agg(
                avg("Rating").alias("Avg_Rating"),
                count("User_ID").alias("Recommendation_Count"),
                sum("Play_Count").alias("Total_Plays")
            ) \
            .orderBy(col("Total_Plays").desc(), col("Avg_Rating").desc())
        
        # Combine: First show unheard songs, then fill remaining with heard songs (most played)
        if unheard_count >= limit:
            # Enough unheard songs, return only unheard
            recommendations = unheard_recommendations.limit(limit)
        elif unheard_count > 0:
            # Mix: unheard songs first, then top played heard songs
            remaining = limit - unheard_count
            recommendations = unheard_recommendations.union(
                heard_recommendations.limit(remaining)
            )
        else:
            # No unheard songs, return only heard songs (most played)
            recommendations = heard_recommendations.limit(limit)
        
        return recommendations
    except Exception as e:
        logger.error(f"Error generating personalized recommendations: {e}")
        return None
