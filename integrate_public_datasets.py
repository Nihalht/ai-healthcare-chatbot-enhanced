"""
Script to integrate publicly available healthcare datasets
This script adds patterns from common healthcare knowledge bases
"""
import json
import os

def add_public_healthcare_knowledge():
    """Add patterns from publicly available healthcare knowledge"""
    
    # Load existing intents
    try:
        with open('data/intents.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {"intents": []}
    
    # Create intent lookup
    intents_dict = {intent['tag']: intent for intent in data['intents']}
    
    # Common healthcare Q&A patterns based on public knowledge
    # These are based on common medical knowledge and FAQ patterns
    
    additional_patterns = {
        "fever": [
            "What causes fever", "Why do I have fever", "Fever treatment at home",
            "How to reduce fever", "Fever medicine", "Fever in adults", "Fever in children",
            "When to worry about fever", "Fever duration", "Fever complications"
        ],
        "cold_flu": [
            "How long does cold last", "Cold vs flu", "Flu prevention", "Cold prevention",
            "Flu vaccine", "Cold treatment", "Flu treatment", "Common cold duration",
            "Flu symptoms duration", "How to prevent cold", "How to prevent flu"
        ],
        "headache": [
            "What causes headaches", "Headache types", "How to prevent headaches",
            "Headache triggers", "Chronic headache", "Headache frequency", "Headache duration"
        ],
        "stomach_pain": [
            "What causes stomach pain", "Stomach pain after eating", "Stomach pain location",
            "Stomach pain diagnosis", "Stomach pain treatment", "Chronic stomach pain"
        ],
        "diabetes_info": [
            "Diabetes type 1 vs type 2", "Diabetes causes", "Diabetes risk factors",
            "Diabetes complications", "Diabetes diet plan", "Diabetes exercise",
            "Diabetes monitoring", "Blood sugar levels", "HbA1c test", "Diabetes prevention"
        ],
        "hypertension": [
            "What causes high blood pressure", "Blood pressure normal range",
            "Hypertension risk factors", "Hypertension complications", "BP medication",
            "Natural ways to lower BP", "Hypertension diet", "DASH diet"
        ],
        "heart_disease": [
            "Heart disease symptoms", "Heart disease risk factors", "Heart disease prevention",
            "Cardiac arrest", "Heart failure", "Arrhythmia", "Heart health tips",
            "Cardiovascular health", "Heart disease diet"
        ],
        "covid19": [
            "COVID symptoms list", "COVID incubation period", "COVID recovery time",
            "COVID long term effects", "COVID prevention", "COVID testing", "COVID isolation period",
            "COVID treatment options", "COVID complications"
        ],
        "mental_health": [
            "Depression symptoms", "Anxiety symptoms", "Mental health resources",
            "Therapy options", "Mental health support", "Stress symptoms", "Panic disorder",
            "Bipolar disorder", "Mental health treatment"
        ],
        "diet": [
            "Healthy eating", "Nutrition basics", "Vitamins and minerals", "Protein sources",
            "Carbohydrates", "Fats in diet", "Fiber benefits", "Antioxidants", "Superfoods",
            "Meal planning", "Portion control", "Calorie counting"
        ],
        "fitness": [
            "Exercise benefits", "Cardio exercises", "Strength training", "Flexibility exercises",
            "Exercise routine", "Workout schedule", "Fitness goals", "Exercise safety",
            "Recovery after exercise", "Exercise and weight loss"
        ],
        "sleep_apnea": [
            "Sleep apnea causes", "Sleep apnea symptoms", "Sleep apnea diagnosis",
            "CPAP machine", "Sleep apnea treatment options", "Sleep apnea complications"
        ],
        "arthritis": [
            "Arthritis types", "Arthritis causes", "Arthritis symptoms", "Arthritis treatment",
            "Rheumatoid arthritis", "Osteoarthritis", "Arthritis pain relief"
        ],
        "asthma": [
            "Asthma causes", "Asthma triggers", "Asthma prevention", "Asthma medication",
            "Asthma management", "Asthma in children", "Exercise induced asthma"
        ],
        "allergy": [
            "Allergy causes", "Allergy symptoms", "Allergy testing", "Allergy treatment",
            "Seasonal allergies", "Food allergies", "Allergy prevention", "Antihistamines"
        ],
        "skin_rash": [
            "Rash causes", "Rash types", "Rash treatment", "Itchy skin causes",
            "Skin conditions", "Dermatitis", "Eczema vs psoriasis"
        ],
        "back_pain": [
            "Back pain causes", "Lower back pain", "Upper back pain", "Back pain treatment",
            "Back pain exercises", "Back pain prevention", "Sciatica", "Herniated disc"
        ],
        "insomnia": [
            "Insomnia causes", "Insomnia treatment", "Sleep hygiene", "Sleep disorders",
            "How to sleep better", "Sleep tips", "Melatonin", "Sleep aids"
        ],
        "medication_questions": [
            "Drug interactions", "Medication side effects", "How to take medication",
            "Medication storage", "Expired medication", "Medication timing", "Generic vs brand"
        ],
        "preventive_care": [
            "Annual physical", "Health screenings", "Vaccination schedule", "Cancer screening",
            "Blood tests", "Health checkup", "Preventive medicine", "Wellness exam"
        ]
    }
    
    # Add additional patterns to existing intents
    for tag, patterns in additional_patterns.items():
        if tag in intents_dict:
            existing_patterns = set(intents_dict[tag].get('patterns', []))
            for pattern in patterns:
                if pattern.lower() not in [p.lower() for p in existing_patterns]:
                    intents_dict[tag]['patterns'].append(pattern)
    
    # Add comprehensive symptom-based patterns
    symptom_patterns = {
        "fever": [
            "temperature is", "running a temp", "have a temp", "elevated temp",
            "body temp", "feverish feeling", "hot flashes", "sweating with fever"
        ],
        "headache": [
            "head pounding", "head throbbing", "head pressure", "head tension",
            "migraine coming", "headache starting", "head hurts bad"
        ],
        "stomach_pain": [
            "stomach cramping", "belly hurting", "tummy pain", "abdominal discomfort",
            "stomach upset", "digestive issues", "gastric problems"
        ],
        "cold_flu": [
            "nose running", "can't stop sneezing", "congested", "stuffy",
            "post nasal drip", "sinus issues", "respiratory symptoms"
        ],
        "emergency": [
            "can't catch breath", "breathing difficult", "severe pain", "unbearable pain",
            "emergency situation", "need immediate help", "urgent medical", "severe symptoms"
        ]
    }
    
    for tag, patterns in symptom_patterns.items():
        if tag in intents_dict:
            existing_patterns = set(intents_dict[tag].get('patterns', []))
            for pattern in patterns:
                if pattern.lower() not in [p.lower() for p in existing_patterns]:
                    intents_dict[tag]['patterns'].append(pattern)
    
    # Convert back to list
    data['intents'] = list(intents_dict.values())
    
    # Save updated intents
    with open('data/intents.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"Public healthcare knowledge integrated!")
    total_patterns = sum(len(intent.get('patterns', [])) for intent in data['intents'])
    print(f"Total patterns after integration: {total_patterns}")

if __name__ == "__main__":
    add_public_healthcare_knowledge()

