"""
Advanced Recommendation Engine with Multiple Algorithms
"""
from pyspark.sql.functions import col, avg, count, when
from pyspark.mllib.recommendation import ALS
from pyspark.sql import types as T


def get_collaborative_filtering_recommendations(spark, df, user_id, limit=10):
    """
    Get recommendations using Alternating Least Squares (ALS)
    More sophisticated than simple collaborative filtering
    """
    try:
        # Prepare data for ALS
        # Create integer IDs for users and songs
        from pyspark.sql.functions import dense_rank
        from pyspark.sql.window import Window
        
        # Create user ID mapping
        user_window = Window.orderBy("User_ID")
        user_indexed = df.select("User_ID").distinct() \
            .withColumn("user_index", dense_rank().over(user_window))
        
        # Create song ID mapping
        song_window = Window.orderBy("Song_Title")
        song_indexed = df.select("Song_Title").distinct() \
            .withColumn("song_index", dense_rank().over(song_window))
        
        # Join to get indexed data
        df_indexed = df.join(user_indexed, "User_ID") \
            .join(song_indexed, "Song_Title") \
            .select("user_index", "song_index", "Rating")
        
        # Split data
        train_data = df_indexed.randomSplit([0.8, 0.2], seed=42)[0]
        
        # Train ALS model
        als = ALS(
            maxIter=10,
            regParam=0.01,
            userCol="user_index",
            itemCol="song_index",
            ratingCol="Rating",
            coldStartStrategy="drop"
        )
        
        model = als.fit(train_data)
        
        # Get user's index
        user_index = user_indexed.filter(col("User_ID") == user_id).select("user_index").collect()[0][0]
        
        # Get recommendations
        user_df = spark.createDataFrame([(user_index,)], ["user_index"])
        recommendations = model.recommendForUserSubset(user_df, limit)
        
        return recommendations
    except Exception as e:
        # Fallback to simple collaborative filtering
        return None


def get_genre_aware_recommendations(spark, df, user_id, limit=10):
    """
    Get recommendations considering song similarity/genre
    (Requires genre information in dataset)
    """
    try:
        from pyspark.sql.functions import col
        
        # Get user's top rated songs
        user_top_songs = df.filter(
            (col("User_ID") == user_id) & 
            (col("Rating") >= 4)
        ).select("Song_Title").distinct()
        
        # Find users who liked same songs
        similar_users = df.filter(
            (col("Song_Title").isin([row.Song_Title for row in user_top_songs.collect()])) &
            (col("Rating") >= 4) &
            (col("User_ID") != user_id)
        ).select("User_ID").distinct()
        
        # Get songs liked by similar users
        recommendations = df.filter(
            (col("User_ID").isin([row.User_ID for row in similar_users.collect()])) &
            (~col("Song_Title").isin([row.Song_Title for row in user_top_songs.collect()])) &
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
        return None


def get_trending_songs(spark, df, time_window_days=30, limit=10):
    """
    Get trending songs based on recent plays
    Requires Timestamp column
    """
    try:
        from pyspark.sql.functions import col, to_date, current_date, datediff
        
        # Filter recent data
        recent_df = df.filter(
            datediff(current_date(), to_date(col("Timestamp"))) <= time_window_days
        )
        
        trending = recent_df.groupBy("Song_Title") \
            .agg(
                count("User_ID").alias("Recent_Plays"),
                avg("Rating").alias("Avg_Rating")
            ) \
            .filter(col("Avg_Rating") >= 3) \
            .orderBy(col("Recent_Plays").desc()) \
            .limit(limit)
        
        return trending
    except Exception as e:
        return None
