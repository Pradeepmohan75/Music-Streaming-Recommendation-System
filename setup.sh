#!/bin/bash

# Music Streaming Recommendation System - Setup Script
# This script handles the installation and setup

set -e

echo "🎵 Music Streaming Recommendation System - Setup"
echo "=================================================="
echo ""

# Check Python installation
echo "✓ Checking Python installation..."
python_version=$(python3 --version 2>&1)
echo "  Found: $python_version"
echo ""

# Install dependencies
echo "✓ Installing dependencies..."
pip install -q -r requirements.txt
echo "  Dependencies installed successfully!"
echo ""

# Check Java installation (required for PySpark)
echo "✓ Checking Java installation..."
if command -v java &> /dev/null; then
    java_version=$(java -version 2>&1 | head -n 1)
    echo "  Found: $java_version"
else
    echo "  ⚠️  Java not found. Installing Java may be required for PySpark."
fi
echo ""

echo "✅ Setup Complete!"
echo ""
echo "📋 Next Steps:"
echo "  1. Start Streamlit: streamlit run app.py"
echo "  2. Open browser: http://localhost:8501"
echo "  3. Click 'Initialize System' button"
echo "  4. Access Spark UI: http://localhost:4040"
echo ""
