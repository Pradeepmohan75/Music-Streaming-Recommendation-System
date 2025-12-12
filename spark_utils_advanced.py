"""
Advanced analytics utilities for the Music Streaming Recommendation System
"""
from pyspark.sql.functions import col, count, avg, sum, max as spark_max, min as spark_min
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def get_genre_analytics(spark, df):
    """
    Get analytics by genre
    """
    try:
        # Check if Genre column exists, otherwise use a default
        if "Genre" in df.columns:
            genre_stats = df.groupBy("Genre") \
                .agg(
                    count("Song_Title").alias("Song_Count"),
                    avg("Rating").alias("Avg_Rating"),
                    sum("Play_Count").alias("Total_Plays")
                ) \
                .orderBy(col("Total_Plays").desc()) \
                .limit(10)
            return genre_stats
        else:
            logger.warning("Genre column not found in dataset")
            return None
    except Exception as e:
        logger.error(f"Error getting genre analytics: {e}")
        return None


def get_artist_analytics(spark, df):
    """
    Get analytics by artist (uses Song_Artist column)
    """
    try:
        # Check if Song_Artist column exists
        if "Song_Artist" in df.columns:
            artist_stats = df.groupBy("Song_Artist") \
                .agg(
                    count("Song_Title").alias("Song_Count"),
                    avg("Rating").alias("Avg_Rating"),
                    sum("Play_Count").alias("Total_Plays")
                ) \
                .orderBy(col("Total_Plays").desc()) \
                .limit(10)
            return artist_stats
        else:
            logger.warning("Song_Artist column not found in dataset")
            return None
    except Exception as e:
        logger.error(f"Error getting artist analytics: {e}")
        return None


def get_rating_distribution(spark, df):
    """
    Get distribution of ratings
    """
    try:
        rating_dist = df.groupBy("Rating") \
            .agg(count("Song_Title").alias("Count")) \
            .orderBy(col("Rating").desc())
        return rating_dist
    except Exception as e:
        logger.error(f"Error getting rating distribution: {e}")
        return None


def get_raw_dataset_sample(spark, df, limit=100, filters=None):
    """
    Get raw dataset sample with optional filters
    filters: dict with column_name: value pairs
    """
    try:
        from pyspark.sql.functions import col
        
        data = df
        
        if filters:
            for col_name, value in filters.items():
                if col_name in df.columns:
                    # For numeric columns, use >= for threshold comparisons
                    if col_name == "Rating" and isinstance(value, int):
                        data = data.filter(col(col_name) >= value)
                    else:
                        # For other columns, use exact match
                        data = data.filter(col(col_name) == value)
        
        return data.limit(limit)
    except Exception as e:
        logger.error(f"Error getting raw dataset: {e}")
        return None
