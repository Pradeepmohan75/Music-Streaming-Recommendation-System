#!/bin/bash

# Music Streaming Recommendation System - Run Script
# This script provides an easy way to run the application

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Get script directory
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo -e "${BLUE}"
echo "🎵 ============================================"
echo "   Music Streaming Recommendation System"
echo "============================================${NC}"
echo ""

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to display menu
show_menu() {
    echo -e "${YELLOW}Select an option:${NC}"
    echo "1) Run Application (Streamlit)"
    echo "2) Run Tests"
    echo "3) Install Dependencies"
    echo "4) Run with Docker"
    echo "5) View Configuration"
    echo "6) View Logs"
    echo "7) Clean Cache"
    echo "8) Exit"
    echo ""
    read -p "Enter choice [1-8]: " choice
}

# Function to check dependencies
check_dependencies() {
    echo -e "${BLUE}Checking dependencies...${NC}"
    
    if command_exists python3; then
        echo -e "${GREEN}✓${NC} Python3 found: $(python3 --version)"
    else
        echo -e "${RED}✗${NC} Python3 not found"
        return 1
    fi
    
    if command_exists pip3 || command_exists pip; then
        echo -e "${GREEN}✓${NC} pip found"
    else
        echo -e "${RED}✗${NC} pip not found"
        return 1
    fi
    
    if command_exists java; then
        echo -e "${GREEN}✓${NC} Java found: $(java -version 2>&1 | head -n 1)"
    else
        echo -e "${YELLOW}⚠${NC} Java not found (required for PySpark)"
        echo "  Install with: sudo apt-get install default-jdk"
    fi
    
    echo ""
    return 0
}

# Function to run application
run_app() {
    echo -e "${GREEN}Starting Streamlit application...${NC}"
    echo "🌐 Opening http://localhost:8501"
    echo ""
    
    # Check if streamlit is installed
    if ! command_exists streamlit; then
        echo -e "${YELLOW}Installing dependencies...${NC}"
        pip install -r requirements.txt
    fi
    
    streamlit run app.py
}

# Function to run tests
run_tests() {
    echo -e "${GREEN}Running tests...${NC}"
    python3 -m pytest test_spark_utils.py -v
}

# Function to install dependencies
install_deps() {
    echo -e "${GREEN}Installing dependencies...${NC}"
    pip install -r requirements.txt
    echo -e "${GREEN}✓ Dependencies installed successfully!${NC}"
}

# Function to run with Docker
run_docker() {
    echo -e "${GREEN}Building and running with Docker...${NC}"
    
    if ! command_exists docker; then
        echo -e "${RED}Docker not found. Please install Docker first.${NC}"
        return 1
    fi
    
    docker-compose up
}

# Function to view configuration
view_config() {
    echo -e "${BLUE}Current Configuration:${NC}"
    echo ""
    cat config.py
}

# Function to view logs
view_logs() {
    if [ -f "logs/app.log" ]; then
        echo -e "${BLUE}Last 50 lines of app.log:${NC}"
        tail -50 logs/app.log
    else
        echo -e "${YELLOW}No logs found yet. Run the application first.${NC}"
    fi
}

# Function to clean cache
clean_cache() {
    echo -e "${GREEN}Cleaning cache...${NC}"
    
    rm -rf __pycache__
    rm -rf .pytest_cache
    rm -rf .streamlit
    find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
    
    echo -e "${GREEN}✓ Cache cleaned successfully!${NC}"
}

# Main loop
while true; do
    show_menu
    
    case $choice in
        1)
            check_dependencies && run_app
            ;;
        2)
            run_tests
            ;;
        3)
            install_deps
            ;;
        4)
            run_docker
            ;;
        5)
            view_config
            ;;
        6)
            view_logs
            ;;
        7)
            clean_cache
            ;;
        8)
            echo -e "${YELLOW}Exiting...${NC}"
            exit 0
            ;;
        *)
            echo -e "${RED}Invalid option. Please try again.${NC}"
            ;;
    esac
    
    echo ""
    read -p "Press Enter to continue..."
    clear
done
