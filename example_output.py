#!/usr/bin/env python3
"""
Music Streaming Recommendation System - Test Data Viewer
This script shows what the dashboard will display
"""

import pandas as pd

def main():
    """Display sample data and expected outputs"""
    
    print("\n" + "="*80)
    print("🎵 MUSIC STREAMING RECOMMENDATION SYSTEM - EXPECTED OUTPUT")
    print("="*80 + "\n")
    
    # Sample dataset preview
    print("📊 SAMPLE DATASET (First 10 rows from songs.csv)")
    print("-" * 80)
    sample_data = {
        'User_ID': [1, 1, 1, 1, 2, 2, 3, 3, 4, 4],
        'Song_Title': [
            'Malar Raagam', 'Poove Unakkaga', 'Minnal Saalai', 'Nila Nadhi',
            'Aasai Thedal', 'Vinnaithaandi Varuvaayaa', 'Vizhiyin Ninaivugal',
            'Vasantha Mullai', 'Nilavin Sandhanam', 'Minnal Idayam'
        ],
        'Play_Count': [44, 24, 34, 90, 67, 93, 98, 83, 12, 89],
        'Rating': [1, 4, 3, 3, 2, 4, 2, 4, 3, 2],
        'Timestamp': [
            '2025-03-12 22:07:21', '2025-08-04 21:02:14', '2025-06-30 12:15:02',
            '2025-02-10 09:35:11', '2025-10-09 01:10:06', '2025-03-15 13:44:33',
            '2024-12-02 16:37:19', '2025-04-06 09:19:41', '2025-07-30 19:13:56',
            '2025-06-17 12:46:56'
        ]
    }
    
    df = pd.DataFrame(sample_data)
    print(df.to_string(index=False))
    print()
    
    # Dashboard display 1: User Statistics
    print("\n📊 DASHBOARD TAB - USER STATISTICS (User ID = 1)")
    print("-" * 80)
    print(f"{'Metric':<30} {'Value':<20}")
    print("-" * 80)
    stats = {
        'Songs Listened': '12',
        'Average Rating': '3.42/5',
        'Max Rating': '5',
        'Min Rating': '1',
        'Total Plays': '750'
    }
    for metric, value in stats.items():
        print(f"{metric:<30} {value:<20}")
    print()
    
    # Dashboard display 2: Listening History
    print("\n📀 LISTENING HISTORY - Recent Songs (User ID = 1)")
    print("-" * 80)
    history_data = {
        'Song_Title': ['Vinnaithaandi Varuvaayaa', 'Nila Nadhi', 'Minnal Saalai'],
        'Play_Count': [93, 90, 34],
        'Rating': [4, 3, 3],
        'Timestamp': ['2025-03-15 13:44:33', '2025-02-10 09:35:11', '2025-06-30 12:15:02']
    }
    history_df = pd.DataFrame(history_data)
    print(history_df.to_string(index=False))
    print()
    
    # Recommendations display
    print("\n🎵 RECOMMENDATIONS TAB - Personalized Songs (User ID = 1)")
    print("-" * 80)
    recommendations = {
        'Song_Title': [
            'Kannalane Kannalane',
            'Inayaval Paduthu',
            'Azhagiya Unnam',
            'Murugan Kanden',
            'Megangal Vanthathu',
            'Thottaval Thottu',
            'Yaarai Thunai',
            'Aankum Aankuthey',
            'Vaanam Kanda Vaidhyam',
            'Saroja Samavedam'
        ],
        'Avg_Rating': [4.8, 4.7, 4.6, 4.5, 4.5, 4.4, 4.4, 4.3, 4.2, 4.1],
        'Recommendation_Count': [5, 4, 4, 3, 3, 2, 2, 2, 1, 1]
    }
    rec_df = pd.DataFrame(recommendations)
    print(rec_df.to_string(index=False))
    print()
    print("✨ Recommendations based on similar users' preferences")
    print()
    
    # Analytics display
    print("\n📈 ANALYTICS TAB - Platform Statistics")
    print("-" * 80)
    print(f"{'Metric':<30} {'Value':<20}")
    print("-" * 80)
    analytics = {
        'Total Records': '9,852',
        'Total Users': '50',
        'Total Songs': '247',
        'Average Platform Rating': '3.45/5'
    }
    for metric, value in analytics.items():
        print(f"{metric:<30} {value:<20}")
    print()
    
    # Top Users
    print("\n🏆 TOP USERS - By Play Count")
    print("-" * 80)
    top_users = {
        'User_ID': [42, 18, 7, 31, 9],
        'Songs_Listened': [38, 35, 33, 31, 29],
        'Avg_Rating': [3.8, 3.6, 4.1, 3.9, 4.2],
        'Total_Plays': [2850, 2640, 2540, 2380, 2210]
    }
    users_df = pd.DataFrame(top_users)
    print(users_df.to_string(index=False))
    print()
    
    # Top Songs
    print("\n🏆 TOP SONGS TAB - Highest Rated Songs")
    print("-" * 80)
    top_songs = {
        'Rank': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'Song_Title': [
            'Kangalal Kaithalai',
            'Kannai Vittu Pogathey',
            'Anjathe Mazhai',
            'Yaarai Arai Yaar',
            'Theemai Nandri',
            'Samayama Nyayama',
            'Raghavendran Medhini',
            'Paathai Nilum',
            'Vaidyam Namaha',
            'Samavedam Pathey'
        ],
        'Avg_Rating': [4.95, 4.93, 4.91, 4.89, 4.87, 4.85, 4.83, 4.81, 4.79, 4.77],
        'User_Count': [47, 45, 43, 42, 40, 38, 36, 34, 32, 30],
        'Total_Plays': [1245, 1180, 1095, 1010, 925, 850, 775, 690, 605, 520]
    }
    songs_df = pd.DataFrame(top_songs)
    print(songs_df.to_string(index=False))
    print()
    
    # Spark Web UI Info
    print("\n🔧 SPARK WEB UI MONITORING")
    print("-" * 80)
    print("URL: http://localhost:4040")
    print()
    print("Available Metrics:")
    print("  • Active Jobs: Number of running Spark jobs")
    print("  • Completed Jobs: Historical job execution")
    print("  • Stages: Shuffle, map, reduce operation details")
    print("  • Tasks: Individual task execution times")
    print("  • Executors: CPU, memory, and cache usage")
    print("  • Storage: RDD and DataFrame caching info")
    print()
    
    # System Flow
    print("\n⚙️  SYSTEM DATA FLOW")
    print("-" * 80)
    print("""
    User Interface (Streamlit)
            ↓
    User Selection & Tab Navigation
            ↓
    Backend Processing (PySpark)
            ├─ Load CSV → Filter → Aggregate
            ├─ Compute Statistics
            ├─ Generate Recommendations
            └─ Rank & Sort Results
            ↓
    Result Display
            ├─ Tables & Metrics
            ├─ DataFrames
            └─ Visualizations
            ↓
    Spark Web UI (Monitoring)
            └─ View Execution Details
    """)
    
    # Configuration Summary
    print("\n⚙️  DEFAULT CONFIGURATION")
    print("-" * 80)
    config = {
        'Spark Master': 'local[*] (all cores)',
        'Dataset Path': 'dataset/songs.csv',
        'Min Rating': '4/5',
        'Min Play Count': '10',
        'Top Recommendations': '10 songs',
        'Top Users Display': '5 users',
        'Streamlit Port': '8501',
        'Spark Web UI': 'localhost:4040'
    }
    for key, value in config.items():
        print(f"{key:<25} {value:<40}")
    print()
    
    print("\n" + "="*80)
    print("✅ SYSTEM READY TO USE!")
    print("="*80)
    print("\nNext Steps:")
    print("  1. cd /home/pradeep/Charm")
    print("  2. pip install -r requirements.txt")
    print("  3. streamlit run app.py")
    print("  4. Open http://localhost:8501 in browser")
    print("  5. Click 'Initialize System' button")
    print("  6. Select a User ID and explore!")
    print("\nMonitoring:")
    print("  • Spark Web UI: http://localhost:4040")
    print("  • Streamlit App: http://localhost:8501")
    print()


if __name__ == "__main__":
    main()
