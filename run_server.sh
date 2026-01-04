#!/bin/bash
# Script to run the healthcare chatbot on port 9999

cd "$(dirname "$0")"

# Activate virtual environment
if [ -d "venv" ]; then
    source venv/bin/activate
else
    echo "Creating virtual environment..."
    python3 -m venv venv
    source venv/bin/activate
    echo "Installing dependencies..."
    pip install -q -r requirements.txt
fi

# Check if dependencies are installed
python3 -c "import flask" 2>/dev/null || {
    echo "Installing missing dependencies..."
    pip install -q flask tensorflow nltk numpy scikit-learn
}

# Run the application
echo "Starting Healthcare Chatbot on port 9999..."
echo "Access the application at: http://localhost:9999"
echo "Press Ctrl+C to stop the server"
echo ""

python3 app.py

