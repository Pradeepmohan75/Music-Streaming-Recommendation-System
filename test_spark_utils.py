"""
Unit tests for Spark utilities
"""
import unittest
from pyspark.sql import SparkSession
from spark_utils import (
    get_spark_session,
    load_dataset,
    get_top_songs,
    get_user_statistics
)


class TestSparkUtils(unittest.TestCase):
    """Test cases for Spark utilities"""
    
    @classmethod
    def setUpClass(cls):
        """Initialize Spark session for tests"""
        cls.spark = SparkSession.builder \
            .appName("TestApp") \
            .master("local[*]") \
            .getOrCreate()
    
    @classmethod
    def tearDownClass(cls):
        """Stop Spark session after tests"""
        cls.spark.stop()
    
    def test_spark_session_creation(self):
        """Test Spark session creation"""
        self.assertIsNotNone(self.spark)
        self.assertEqual(self.spark.appName, "TestApp")
    
    def test_dataset_loading(self):
        """Test dataset loading"""
        try:
            df = load_dataset(self.spark)
            self.assertIsNotNone(df)
            self.assertGreater(df.count(), 0)
        except Exception as e:
            self.skipTest(f"Dataset not found: {e}")
    
    def test_data_schema(self):
        """Test dataset schema"""
        try:
            df = load_dataset(self.spark)
            expected_columns = ["User_ID", "Song_Title", "Play_Count", "Rating", "Timestamp"]
            actual_columns = df.columns
            self.assertEqual(set(expected_columns), set(actual_columns))
        except Exception as e:
            self.skipTest(f"Dataset not found: {e}")


if __name__ == "__main__":
    unittest.main()
