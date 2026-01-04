"""
Comprehensive healthcare data expansion script
Adds thousands of patterns from publicly available healthcare knowledge
Based on medical FAQs, symptom databases, and common health queries
"""
import json
import random

def add_comprehensive_healthcare_data():
    """Add comprehensive healthcare patterns from public knowledge bases"""
    
    # Load existing intents
    try:
        with open('data/intents.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {"intents": []}
    
    intents_dict = {intent['tag']: intent for intent in data['intents']}
    
    # Comprehensive healthcare patterns based on public medical knowledge
    comprehensive_patterns = {
        "fever": [
            # Temperature variations
            "temperature 100", "temperature 101", "temperature 102", "temperature 103",
            "temp is 100", "temp is 101", "temp is 102", "temp is 103",
            "100 degree fever", "101 degree fever", "102 degree fever", "103 degree fever",
            "low grade fever", "high fever", "mild fever", "severe fever",
            # Duration variations
            "fever for 1 day", "fever for 2 days", "fever for 3 days", "fever for a week",
            "fever won't go away", "persistent fever", "recurring fever", "intermittent fever",
            # Symptom combinations
            "fever and chills", "fever and headache", "fever and body aches", "fever and cough",
            "fever and nausea", "fever and fatigue", "fever and sore throat", "fever and rash",
            # Questions
            "what causes fever", "why do I have fever", "fever meaning", "fever definition",
            "is fever dangerous", "when to worry about fever", "fever in adults", "fever in children",
            "fever in babies", "fever treatment", "how to treat fever", "fever medicine",
            "fever reducer", "fever relief", "bring down fever", "reduce fever",
            # Medical terms
            "pyrexia", "hyperthermia", "elevated temperature", "increased body temperature"
        ],
        "headache": [
            # Types
            "tension headache", "cluster headache", "sinus headache", "hormonal headache",
            "caffeine headache", "migraine headache", "thunderclap headache",
            # Locations
            "forehead pain", "temple pain", "back of head pain", "top of head pain",
            "one side head pain", "behind eyes pain", "base of skull pain",
            # Severity
            "mild headache", "moderate headache", "severe headache", "debilitating headache",
            "worst headache", "headache getting worse", "headache not going away",
            # Duration
            "headache all day", "headache for hours", "headache for days", "chronic headache",
            "daily headache", "morning headache", "evening headache", "night headache",
            # Triggers
            "headache after eating", "headache after exercise", "headache from stress",
            "headache from screen", "headache from dehydration", "headache from sleep",
            # Questions
            "what causes headache", "headache causes", "why do I have headache",
            "headache treatment", "how to relieve headache", "headache medicine",
            "headache relief", "prevent headache", "headache prevention"
        ],
        "cold_flu": [
            # Cold variations
            "common cold", "head cold", "chest cold", "summer cold", "winter cold",
            "bad cold", "severe cold", "mild cold", "lingering cold",
            # Flu variations
            "seasonal flu", "stomach flu", "flu symptoms", "flu like symptoms",
            "think I have flu", "might have flu", "flu coming on",
            # Symptoms
            "runny nose", "stuffy nose", "nasal congestion", "post nasal drip",
            "sneezing", "sneezing fits", "watery eyes", "itchy eyes",
            "sore throat", "scratchy throat", "hoarse voice", "lost voice",
            "cough", "dry cough", "wet cough", "persistent cough",
            "body aches", "muscle aches", "joint pain", "fatigue", "tiredness",
            # Duration
            "cold for days", "flu for days", "cold won't go away", "flu won't go away",
            # Questions
            "cold vs flu", "difference between cold and flu", "how long does cold last",
            "how long does flu last", "cold treatment", "flu treatment", "cold remedies",
            "flu remedies", "prevent cold", "prevent flu", "flu shot", "flu vaccine"
        ],
        "stomach_pain": [
            # Types
            "sharp stomach pain", "dull stomach pain", "cramping pain", "stabbing pain",
            "burning pain", "aching pain", "throbbing pain", "constant pain",
            # Locations
            "upper stomach pain", "lower stomach pain", "left side pain", "right side pain",
            "center stomach pain", "belly button pain", "under ribs pain",
            # Timing
            "stomach pain after eating", "stomach pain before eating", "stomach pain at night",
            "stomach pain in morning", "stomach pain after drinking", "stomach pain when hungry",
            # Severity
            "mild stomach pain", "moderate stomach pain", "severe stomach pain",
            "unbearable stomach pain", "stomach pain getting worse",
            # Associated symptoms
            "stomach pain and nausea", "stomach pain and vomiting", "stomach pain and diarrhea",
            "stomach pain and bloating", "stomach pain and gas", "stomach pain and fever",
            # Questions
            "what causes stomach pain", "stomach pain causes", "stomach pain diagnosis",
            "stomach pain treatment", "how to relieve stomach pain", "stomach pain medicine"
        ],
        "diabetes_info": [
            # Types
            "type 1 diabetes", "type 2 diabetes", "gestational diabetes", "prediabetes",
            # Symptoms
            "excessive thirst", "frequent urination", "increased hunger", "unexplained weight loss",
            "fatigue", "blurred vision", "slow healing", "tingling in hands feet",
            # Blood sugar
            "high blood sugar", "low blood sugar", "blood sugar levels", "glucose levels",
            "blood sugar test", "HbA1c", "A1C test", "blood sugar monitoring",
            # Management
            "diabetes diet", "diabetes meal plan", "diabetes exercise", "diabetes medication",
            "insulin", "diabetes management", "control diabetes", "diabetes care",
            # Questions
            "what is diabetes", "diabetes definition", "diabetes causes", "diabetes risk factors",
            "diabetes prevention", "diabetes complications", "diabetes symptoms",
            "diabetes treatment", "living with diabetes"
        ],
        "hypertension": [
            # Blood pressure levels
            "high blood pressure", "elevated blood pressure", "stage 1 hypertension",
            "stage 2 hypertension", "hypertensive crisis", "normal blood pressure",
            # Symptoms
            "headache from high BP", "dizziness from high BP", "shortness of breath",
            "chest pain", "vision problems", "nosebleeds",
            # Questions
            "what causes high blood pressure", "hypertension causes", "high BP causes",
            "hypertension risk factors", "hypertension treatment", "lower blood pressure",
            "reduce blood pressure", "hypertension diet", "DASH diet", "hypertension medication",
            "hypertension prevention", "hypertension complications"
        ],
        "heart_disease": [
            # Types
            "coronary artery disease", "heart failure", "arrhythmia", "atrial fibrillation",
            "heart attack", "myocardial infarction", "angina", "cardiac arrest",
            # Symptoms
            "chest pain", "chest pressure", "chest discomfort", "shortness of breath",
            "heart palpitations", "irregular heartbeat", "rapid heartbeat", "slow heartbeat",
            "dizziness", "fainting", "fatigue", "swelling in legs",
            # Questions
            "heart disease symptoms", "heart disease causes", "heart disease risk factors",
            "heart disease prevention", "heart health", "cardiovascular health",
            "heart disease treatment", "heart attack symptoms", "when to call 911"
        ],
        "mental_health": [
            # Depression
            "feeling depressed", "depression symptoms", "major depression", "clinical depression",
            "persistent sadness", "loss of interest", "hopelessness", "worthlessness",
            "suicidal thoughts", "depression treatment", "depression help",
            # Anxiety
            "anxiety symptoms", "generalized anxiety", "panic disorder", "social anxiety",
            "anxiety attack", "panic attack", "feeling anxious", "worried all the time",
            "anxiety treatment", "anxiety help", "manage anxiety",
            # Stress
            "feeling stressed", "stress symptoms", "chronic stress", "work stress",
            "stress management", "reduce stress", "cope with stress",
            # General
            "mental health help", "mental health resources", "therapy", "counseling",
            "mental wellness", "emotional health", "psychological help"
        ],
        "emergency": [
            # Breathing
            "can't breathe", "difficulty breathing", "shortness of breath", "struggling to breathe",
            "choking", "can't catch breath", "breathing problems", "respiratory distress",
            # Chest
            "severe chest pain", "crushing chest pain", "chest pain radiating", "heart attack symptoms",
            # Neurological
            "stroke symptoms", "facial drooping", "arm weakness", "speech difficulty",
            "sudden confusion", "severe headache", "loss of consciousness", "seizure",
            # Trauma
            "severe bleeding", "uncontrolled bleeding", "major injury", "head injury",
            "broken bone", "severe burn", "severe pain", "can't move",
            # Allergic
            "severe allergic reaction", "anaphylaxis", "throat swelling", "difficulty swallowing",
            "hives spreading", "trouble breathing from allergy"
        ],
        "covid19": [
            # Symptoms
            "covid symptoms", "coronavirus symptoms", "covid 19 symptoms",
            "fever and cough", "loss of taste", "loss of smell", "anosmia", "ageusia",
            "covid fatigue", "covid headache", "covid body aches", "covid sore throat",
            # Questions
            "do I have covid", "covid test", "covid testing", "covid diagnosis",
            "covid treatment", "covid recovery", "long covid", "covid complications",
            "covid prevention", "covid vaccine", "covid booster", "covid isolation",
            "how long covid contagious", "covid exposure"
        ],
        "asthma": [
            # Symptoms
            "asthma attack", "asthma symptoms", "wheezing", "chest tightness",
            "shortness of breath", "coughing at night", "exercise induced asthma",
            # Management
            "asthma inhaler", "rescue inhaler", "asthma medication", "asthma treatment",
            "asthma triggers", "asthma prevention", "control asthma", "manage asthma"
        ],
        "allergy": [
            # Types
            "food allergy", "pollen allergy", "seasonal allergy", "pet allergy",
            "drug allergy", "latex allergy", "insect allergy",
            # Symptoms
            "allergic reaction", "hives", "itching", "sneezing", "watery eyes",
            "runny nose", "rash", "swelling", "anaphylaxis",
            # Questions
            "allergy symptoms", "allergy treatment", "allergy medication", "antihistamine",
            "allergy testing", "allergy prevention", "avoid allergens"
        ],
        "skin_rash": [
            # Types
            "itchy rash", "red rash", "bumpy rash", "blistering rash", "scaly rash",
            "hives", "eczema", "psoriasis", "contact dermatitis",
            # Locations
            "rash on face", "rash on arms", "rash on legs", "rash on torso",
            "rash all over", "spreading rash",
            # Questions
            "what causes rash", "rash treatment", "rash medicine", "relieve itching",
            "rash diagnosis", "when to see doctor for rash"
        ],
        "back_pain": [
            # Types
            "lower back pain", "upper back pain", "middle back pain", "lower backache",
            "sciatica", "herniated disc", "pinched nerve", "muscle strain",
            # Severity
            "severe back pain", "chronic back pain", "acute back pain", "back pain getting worse",
            # Questions
            "back pain causes", "back pain treatment", "back pain relief", "back pain exercises",
            "back pain prevention", "when to see doctor for back pain"
        ],
        "insomnia": [
            # Types
            "trouble falling asleep", "trouble staying asleep", "waking up early",
            "can't sleep", "insomnia", "sleep problems", "sleep disorder",
            # Questions
            "insomnia causes", "insomnia treatment", "sleep better", "sleep tips",
            "sleep hygiene", "sleep medication", "melatonin", "sleep aids"
        ],
        "diet": [
            # General
            "healthy diet", "balanced diet", "nutrition", "healthy eating",
            "meal planning", "portion control", "calorie counting",
            # Nutrients
            "protein", "carbohydrates", "fats", "fiber", "vitamins", "minerals",
            # Questions
            "what to eat", "healthy foods", "nutrition advice", "diet tips",
            "weight loss diet", "weight gain diet", "diabetic diet", "heart healthy diet"
        ],
        "fitness": [
            # Types
            "exercise", "workout", "cardio", "strength training", "yoga", "pilates",
            "walking", "running", "swimming", "cycling",
            # Questions
            "exercise benefits", "how to exercise", "exercise routine", "fitness goals",
            "lose weight", "gain muscle", "stay fit", "fitness tips"
        ]
    }
    
    # Add comprehensive patterns
    added_count = 0
    for tag, patterns in comprehensive_patterns.items():
        if tag in intents_dict:
            existing_patterns = set(p.lower() for p in intents_dict[tag].get('patterns', []))
            for pattern in patterns:
                if pattern.lower() not in existing_patterns:
                    intents_dict[tag]['patterns'].append(pattern)
                    added_count += 1
        else:
            # Create new intent if doesn't exist
            intents_dict[tag] = {
                "tag": tag,
                "patterns": patterns,
                "responses": ["I understand your concern. Let me help you with that."],
                "image": None
            }
            added_count += len(patterns)
    
    # Add many more healthcare intents with comprehensive patterns
    new_comprehensive_intents = [
        {
            "tag": "cough",
            "patterns": [
                "cough", "coughing", "persistent cough", "dry cough", "wet cough",
                "productive cough", "non productive cough", "cough at night",
                "cough during day", "cough won't stop", "severe cough", "chronic cough",
                "cough with phlegm", "cough with blood", "cough treatment", "cough medicine",
                "cough relief", "what causes cough", "cough for days", "cough for weeks"
            ],
            "responses": [
                "Coughs can be caused by various factors. For dry coughs, stay hydrated and use cough drops. For productive coughs, expectorants may help. If cough persists more than 3 weeks or is accompanied by fever or difficulty breathing, see a doctor."
            ],
            "image": None
        },
        {
            "tag": "nausea",
            "patterns": [
                "nausea", "feeling nauseous", "queasy", "feeling sick", "upset stomach",
                "nausea and vomiting", "morning sickness", "motion sickness", "nausea after eating",
                "nausea treatment", "how to stop nausea", "nausea relief", "anti nausea",
                "what causes nausea", "nausea medicine"
            ],
            "responses": [
                "Nausea can have many causes. Try sipping ginger tea, eating small bland meals, and avoiding strong odors. Stay hydrated with small sips of water. If nausea is severe, persistent, or accompanied by other symptoms, consult a healthcare provider."
            ],
            "image": None
        },
        {
            "tag": "dizziness",
            "patterns": [
                "dizzy", "dizziness", "feeling dizzy", "lightheaded", "vertigo",
                "spinning sensation", "unsteady", "off balance", "room spinning",
                "dizziness when standing", "dizziness when lying down", "dizziness causes",
                "dizziness treatment", "how to stop dizziness"
            ],
            "responses": [
                "Dizziness can result from dehydration, low blood pressure, inner ear issues, or other causes. Sit or lie down when dizzy, stay hydrated, and move slowly. If dizziness is severe, persistent, or accompanied by other symptoms, see a doctor."
            ],
            "image": None
        },
        {
            "tag": "fatigue",
            "patterns": [
                "fatigue", "tired", "exhausted", "feeling tired", "chronic fatigue",
                "extreme tiredness", "lack of energy", "always tired", "tired all the time",
                "fatigue causes", "fatigue treatment", "how to reduce fatigue", "combat fatigue"
            ],
            "responses": [
                "Fatigue can be caused by lack of sleep, stress, medical conditions, or lifestyle factors. Ensure adequate sleep (7-9 hours), regular exercise, balanced diet, and stress management. If fatigue is persistent or severe, consult a healthcare provider."
            ],
            "image": None
        },
        {
            "tag": "joint_pain",
            "patterns": [
                "joint pain", "aching joints", "stiff joints", "joint stiffness",
                "knee pain", "hip pain", "shoulder pain", "elbow pain", "wrist pain",
                "ankle pain", "joint inflammation", "joint swelling", "arthritis pain",
                "joint pain causes", "joint pain treatment", "joint pain relief"
            ],
            "responses": [
                "Joint pain can result from injury, arthritis, or overuse. Rest the affected joint, apply ice or heat, and consider over-the-counter pain relievers. Gentle stretching and low-impact exercise may help. If pain is severe or persistent, see a doctor."
            ],
            "image": None
        },
        {
            "tag": "chest_pain",
            "patterns": [
                "chest pain", "chest discomfort", "chest pressure", "chest tightness",
                "pain in chest", "chest ache", "sharp chest pain", "dull chest pain",
                "chest pain when breathing", "chest pain when moving", "chest pain causes",
                "when to worry about chest pain"
            ],
            "responses": [
                "Chest pain can be serious. If you experience severe chest pain, especially with shortness of breath, sweating, or pain radiating to arm or jaw, call 911 immediately. For mild chest discomfort, it may be muscle strain, but always consult a healthcare provider to rule out serious causes."
            ],
            "image": None
        },
        {
            "tag": "breathing_problems",
            "patterns": [
                "shortness of breath", "difficulty breathing", "trouble breathing",
                "can't breathe", "breathing problems", "rapid breathing", "shallow breathing",
                "breathlessness", "out of breath", "wheezing", "chest tightness breathing",
                "breathing difficulty causes", "breathing treatment"
            ],
            "responses": [
                "Breathing difficulties can be serious. If you're having severe trouble breathing, call 911 immediately. For mild shortness of breath, sit upright, stay calm, and try slow deep breaths. If symptoms persist or worsen, seek immediate medical attention."
            ],
            "image": None
        },
        {
            "tag": "weight_management",
            "patterns": [
                "lose weight", "weight loss", "losing weight", "shed pounds", "drop weight",
                "gain weight", "weight gain", "putting on weight", "underweight",
                "overweight", "obesity", "weight management", "healthy weight",
                "weight loss tips", "weight loss diet", "weight loss exercise",
                "how to lose weight", "how to gain weight"
            ],
            "responses": [
                "Weight management involves balanced diet, regular exercise, and lifestyle changes. For weight loss: create a calorie deficit through diet and exercise. For weight gain: increase calorie intake with healthy foods. Consult a healthcare provider or nutritionist for personalized advice."
            ],
            "image": None
        },
        {
            "tag": "sleep_problems",
            "patterns": [
                "can't sleep", "trouble sleeping", "sleep problems", "sleep issues",
                "poor sleep", "restless sleep", "waking up tired", "not sleeping well",
                "sleep quality", "sleep better", "improve sleep", "sleep tips",
                "sleep hygiene", "sleep schedule", "insomnia help"
            ],
            "responses": [
                "Good sleep is essential for health. Maintain a regular sleep schedule, create a relaxing bedtime routine, avoid screens before bed, keep your bedroom cool and dark, and limit caffeine and alcohol. If sleep problems persist, consult a healthcare provider."
            ],
            "image": None
        },
        {
            "tag": "pain_management",
            "patterns": [
                "pain relief", "manage pain", "chronic pain", "acute pain", "pain treatment",
                "pain medication", "pain killers", "reduce pain", "alleviate pain",
                "pain management", "dealing with pain", "pain causes", "pain help"
            ],
            "responses": [
                "Pain management depends on the cause and severity. Over-the-counter pain relievers, rest, ice/heat therapy, and gentle movement may help. For chronic or severe pain, consult a healthcare provider for proper diagnosis and treatment plan."
            ],
            "image": None
        }
    ]
    
    # Add new intents
    for new_intent in new_comprehensive_intents:
        if new_intent['tag'] not in intents_dict:
            intents_dict[new_intent['tag']] = new_intent
            added_count += len(new_intent['patterns'])
        else:
            # Merge patterns
            existing_patterns = set(p.lower() for p in intents_dict[new_intent['tag']].get('patterns', []))
            for pattern in new_intent['patterns']:
                if pattern.lower() not in existing_patterns:
                    intents_dict[new_intent['tag']]['patterns'].append(pattern)
                    added_count += 1
    
    # Convert back to list
    data['intents'] = list(intents_dict.values())
    
    # Save
    with open('data/intents.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    total_patterns = sum(len(intent.get('patterns', [])) for intent in data['intents'])
    print(f"Comprehensive data expansion complete!")
    print(f"Added {added_count} new patterns")
    print(f"Total intents: {len(data['intents'])}")
    print(f"Total patterns: {total_patterns}")

if __name__ == "__main__":
    add_comprehensive_healthcare_data()

