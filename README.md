# AI Healthcare Chatbot Enhanced 🏥

![AI Healthcare Chatbot Demo](demo_screenshot.png)

## Overview

**AI Healthcare Chatbot Enhanced** is a comprehensive, AI-powered medical assistant designed to provide preliminary health information, symptom analysis, and general medical guidance. Built with **Python (Flask)** and **TensorFlow**, it uses Natural Language Processing (NLP) to understand user queries and respond with accurate, context-aware advice.

The project features a **premium, responsive Dashboard UI** with sidebar navigation, markdown rendering, and emergency support features, making it suitable for both desktop and mobile use.

## 🚀 Key Features

*   **🤖 Intelligent Diagnosis**: Uses a trained Neural Network (Deep Learning) to classify symptoms and predict potential conditions.
*   **🩺 Comprehensive Database**: Trained on a vast dataset of medical patterns, covering symptoms for common ailments like Flu, Allergies, Migraines, and more.
*   **💬 Natural Language Understanding**: NLP-powered intent recognition allows users to describe symptoms in their own words.
*   **🎨 Premium Dashboard UI**:
    *   Modern **Glassmorphism** design with a teal/medical blue theme.
    *   **Sidebar Navigation** for easy access to chat, history, and reports.
    *   **Markdown Support** for rich text responses (lists, bold text).
    *   **Responsive Layout** that adapts to desktop (wide view) and mobile.
*   **🚨 Emergency Features**: Prominent "Emergency Call" button and automatic disclaimer alerts for critical situations.

## 🛠️ How It Works

1.  **Data Processing**: The system ingests a dataset of medical intents (symptoms -> tag -> responses).
2.  **Training**: A Neural Network (Sequential Model in TensorFlow/Keras) is trained on bag-of-words vectors representing user inputs.
3.  **Inference**:
    *   When a user types a message, it is tokenized and lemmatized.
    *   The model predicts the class (tag) of the input.
    *   A response is selected from the associated intent cluster.
4.  **Frontend**: The Flask backend serves a dynamic HTML5/CSS3 interface. JavaScript handles the chat flow, sending asynchronous requests to the inference engine.

## 💻 Tech Stack

*   **Backend**: Python 3.11+, Flask
*   **AI/ML**: TensorFlow, Keras, NLTK, NumPy
*   **Frontend**: HTML5, CSS3 (Vanilla), JavaScript (jQuery), Marked.js
*   **Deployment**: Ready for production WSGI servers (Gunicorn/uWSGI)

## 📦 Installation & Setup

1.  **Clone the Repository**
    ```bash
    git clone https://github.com/YOUR_USERNAME/ai-healthcare-chatbot-enhanced.git
    cd ai-healthcare-chatbot-enhanced
    ```

2.  **Run the Setup Script**
    This script will automatically create a virtual environment, install dependencies, and start the server.
    ```bash
    chmod +x run_server.sh
    ./run_server.sh
    ```

    *Alternatively, manually:*
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    python app.py
    ```

3.  **Access the App**
    Open your browser and navigate to: [http://localhost:9999](http://localhost:9999)

## ⚠️ Disclaimer

**This AI bot is for educational and informational purposes only.** It is NOT a substitute for professional medical advice, diagnosis, or treatment. Always seek the advice of your physician or qualified health provider with any questions you may have regarding a medical condition.

---
*Created by [Your Name]*
