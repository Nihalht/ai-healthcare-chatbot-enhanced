import random
import json
import pickle
import numpy as np
import nltk
from nltk.stem import WordNetLemmatizer
from tensorflow.keras.models import load_model

# Initialize
lemmatizer = WordNetLemmatizer()

# Load artifacts
# Note: These paths assume running from project root (app.py) or src/ but we need to be careful with paths.
# We will assume running from project root for app.py
try:
    model = load_model('src/chatbot_model.h5')
    intents = json.loads(open('data/intents.json').read())
    words = pickle.load(open('src/words.pkl', 'rb'))
    classes = pickle.load(open('src/classes.pkl', 'rb'))
except Exception as e:
    # Fallback or error handling if files not found yet (during dev)
    print(f"Error loading model/artifacts: {e}")
    model = None
    intents = None
    words = None
    classes = None

def clean_up_sentence(sentence):
    sentence_words = nltk.word_tokenize(sentence)
    sentence_words = [lemmatizer.lemmatize(word.lower()) for word in sentence_words]
    return sentence_words

def bow(sentence, words, show_details=True):
    sentence_words = clean_up_sentence(sentence)
    bag = [0] * len(words)
    for s in sentence_words:
        for i, w in enumerate(words):
            if w == s:
                bag[i] = 1
                if show_details:
                    print(f"found in bag: {w}")
    return np.array(bag)

def predict_class(sentence, model):
    if model is None:
        return []
    
    p = bow(sentence, words, show_details=False)
    res = model.predict(np.array([p]), verbose=0)[0]
    ERROR_THRESHOLD = 0.25  # Lower threshold to catch more intents, model is more accurate now
    results = [[i, r] for i, r in enumerate(res) if r > ERROR_THRESHOLD]
    
    results.sort(key=lambda x: x[1], reverse=True)
    return_list = []
    for r in results:
        return_list.append({"intent": classes[r[0]], "probability": float(r[1])})
    return return_list

def get_response(ints, intents_json):
    if not ints:
        return {
            "response": "I apologize, but I'm having difficulty understanding your question. Could you please rephrase it or provide more specific details? I'm here to help with health-related questions, symptom guidance, and general medical information. For medical emergencies, please call 911 immediately. If you're experiencing urgent symptoms, don't hesitate to seek immediate medical attention.",
            "image": None
        }
    
    # Use the intent with highest probability
    tag = ints[0]['intent']
    probability = ints[0].get('probability', 0)
    
    # Get additional context from multiple intents if available
    secondary_intents = ints[1:3] if len(ints) > 1 else []
    
    list_of_intents = intents_json['intents']
    for i in list_of_intents:
        if i['tag'] == tag:
            # Select response based on confidence level
            responses = i.get('responses', [])
            if not responses:
                continue
            
            # For high confidence (>0.8), use responses as-is
            # For lower confidence, we might want to add disclaimers
            if probability > 0.8:
                result = random.choice(responses)
            elif probability > 0.5:
                # Medium confidence - use response but acknowledge uncertainty
                result = random.choice(responses)
                if "I understand" not in result and "Let me provide" not in result:
                    result = f"I believe you're asking about {tag.replace('_', ' ')}. {result}"
            else:
                # Lower confidence - use response with clarification
                result = random.choice(responses)
                result = f"Based on your question, I think you might be asking about {tag.replace('_', ' ')}. {result}\n\nIf this doesn't address your concern, please provide more details and I'll be happy to help further."
            
            image = i.get('image')
            
            # Add confidence indicator for debugging (optional, can be removed in production)
            # result += f"\n\n[Confidence: {probability:.2%}]"
            
            return {"response": result, "image": image}
    
    # Fallback if tag not found
    return {
        "response": "I apologize, but I couldn't find a specific match for your question in my knowledge base. Could you please rephrase your question or provide more details? I can help with various health topics including: symptoms, conditions, treatments, medications, preventive care, and general wellness. For medical emergencies, please call 911 immediately.",
        "image": None
    }

def chatbot_response(msg):
    if model is None:
        return {
            "response": "I apologize, but the AI model is not currently loaded. This may be due to a system error or the model not being trained yet. Please ensure the model has been properly trained and the system is fully initialized. If this issue persists, please contact technical support.",
            "image": None
        }
    
    if not msg or not msg.strip():
        return {
            "response": "Hello! I'm your AI healthcare assistant, ready to help with your health questions. Please provide a question or describe your health concern, and I'll do my best to provide accurate, helpful information. Remember: for medical emergencies, always call 911 immediately.",
            "image": None
        }
    
    # Clean and preprocess the message (but preserve original for context)
    original_msg = msg.strip()
    msg_processed = original_msg.lower()
    
    # Predict intent
    ints = predict_class(msg_processed, model)
    
    # Get response
    res = get_response(ints, intents)
    
    # Enhance response with context if needed
    if res and res.get('response'):
        response = res['response']
        
        # Add personalized touch for very short queries
        if len(original_msg.split()) <= 3 and 'greeting' not in str(ints[0].get('intent', '')).lower():
            # For very short queries, ensure response is comprehensive
            if len(response) < 200:
                response = f"Thank you for your question about '{original_msg}'. {response}"
        
        res['response'] = response
    
    return res
