#!/bin/bash
# Script to train the healthcare chatbot model with expanded data

echo "Starting model training..."
echo "This may take several minutes..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Run training script
cd src
python3 train.py

echo "Training complete!"
echo "Model saved to src/chatbot_model.h5"

