"""
Script to expand training data with comprehensive healthcare patterns
This integrates publicly available healthcare knowledge and expands existing intents
"""
import json
import os

def expand_intents():
    """Expand intents with comprehensive patterns based on healthcare knowledge"""
    
    # Load existing intents
    try:
        with open('data/intents.json', 'r') as f:
            data = json.load(f)
    except FileNotFoundError:
        data = {"intents": []}
    
    # Create a dictionary for easy lookup and updating
    intents_dict = {intent['tag']: intent for intent in data['intents']}
    
    # Comprehensive pattern expansions for existing intents
    expansions = {
        "greeting": [
            "Hi", "Hello", "Hey", "How are you", "Is anyone there?", "Good day", "Greetings", 
            "Hola", "Good morning", "Good evening", "Good afternoon", "Hi there", "Hello there",
            "Hey there", "What's up", "Howdy", "Greetings", "Nice to meet you", "Pleased to meet you",
            "Good to see you", "Welcome", "Hiya", "Yo", "Sup", "Morning", "Evening", "Afternoon",
            "Hello doctor", "Hi doc", "Need help", "Can you help me", "I need assistance",
            "Are you there", "Anyone available", "Help please", "I have a question"
        ],
        "goodbye": [
            "Bye", "See you later", "Goodbye", "I'm done", "Exit", "Quit", "Talk to you later",
            "See ya", "Later", "Bye bye", "Farewell", "Take care", "Catch you later", "Until next time",
            "Have a good day", "Have a nice day", "Thanks bye", "Thank you goodbye", "That's all",
            "I'm finished", "Done talking", "No more questions", "All set", "That's it"
        ],
        "thanks": [
            "Thanks", "Thank you", "That's helpful", "Thanks a lot", "Appreciate it", "Thank you so much",
            "Much appreciated", "Thanks a bunch", "I appreciate it", "Thank you very much", "Thx",
            "Thanks for your help", "You're helpful", "That helped", "Perfect thanks", "Great thanks",
            "Awesome thanks", "Thanks for the info", "Helpful thanks", "Grateful", "Much thanks"
        ],
        "fever": [
            "I have a fever", "My body feels hot", "I have a high temperature", "fever symptoms",
            "feeling feverish", "shivering and hot", "I'm running a temperature", "My temperature is high",
            "I feel hot", "Body temperature is elevated", "Running a fever", "Have a temp", "Feverish",
            "Hot and cold", "Chills and fever", "High temp", "Elevated temperature", "Fever and chills",
            "My fever won't go down", "Persistent fever", "Fever for days", "What to do for fever",
            "How to treat fever", "Fever remedies", "Fever treatment", "Temperature rising",
            "Feel like I'm burning up", "Sweating with fever", "Fever headache", "Fever body aches"
        ],
        "cold_flu": [
            "I have a cold", "Runny nose", "I have the flu", "Sore throat", "Coughing", "Sneezing",
            "Blocked nose", "Stuffy nose", "Nasal congestion", "Common cold", "Flu symptoms",
            "Cold symptoms", "Sniffling", "Nose running", "Post nasal drip", "Sinus congestion",
            "Head cold", "Chest cold", "Flu like symptoms", "Feeling under the weather",
            "Catching a cold", "Got the flu", "Cold and cough", "Sneezing fits", "Runny eyes",
            "Watery eyes", "Sinus pressure", "Nasal discharge", "Phlegm", "Mucus", "Cough and cold",
            "Flu season", "Cold remedies", "How to treat cold", "Cold medicine", "Flu treatment"
        ],
        "headache": [
            "I have a headache", "My head hurts", "Migraine", "Severe headache", "Throbbing pain in head",
            "head feels heavy", "Head pain", "Headache pain", "Pounding head", "Headache won't go away",
            "Tension headache", "Sinus headache", "Cluster headache", "Headache relief", "Headache remedies",
            "How to treat headache", "Headache medicine", "Headache symptoms", "Pressure in head",
            "Head feels tight", "Headache and nausea", "Headache and dizziness", "Chronic headache",
            "Recurring headache", "Morning headache", "Headache after eating", "Headache from stress"
        ],
        "stomach_pain": [
            "I have stomach pain", "My stomach hurts", "Abdominal pain", "Indigestion", "Stomach ache",
            "Belly ache", "Gastric pain", "Stomach discomfort", "Belly pain", "Tummy ache", "Gut pain",
            "Stomach cramps", "Abdominal cramps", "Stomach upset", "Upset stomach", "Stomach issues",
            "Digestive pain", "Stomachache", "Belly hurts", "Tummy hurts", "Stomach burning",
            "Stomach bloating", "Gas pain", "Stomach gurgling", "Nausea and stomach pain",
            "Stomach pain after eating", "Lower abdominal pain", "Upper stomach pain", "Stomach pain relief"
        ],
        "emergency": [
            "I can't breathe", "Chest pain", "Fainted", "Bleeding heavily", "Heart attack", "Unconscious",
            "Stroke symptoms", "Can't breathe properly", "Shortness of breath", "Difficulty breathing",
            "Severe chest pain", "Heart attack symptoms", "Stroke signs", "Severe bleeding", "Uncontrolled bleeding",
            "Lost consciousness", "Passed out", "Severe allergic reaction", "Anaphylaxis", "Severe injury",
            "Major trauma", "Severe burn", "Poisoning", "Overdose", "Severe head injury", "Broken bone",
            "Severe pain", "Can't move", "Paralysis", "Severe dizziness", "Severe confusion",
            "Severe dehydration", "Severe vomiting", "Severe diarrhea", "Severe fever", "Seizure",
            "Choking", "Severe asthma attack", "Severe allergic reaction", "Call 911", "Emergency help"
        ],
        "diabetes_info": [
            "What is diabetes", "Sugar symptoms", "Diabetic advice", "High blood sugar signs",
            "Diabetes symptoms", "Type 2 diabetes", "Type 1 diabetes", "Blood sugar high",
            "High glucose", "Diabetes management", "Diabetic diet", "Diabetes treatment",
            "Diabetes causes", "Diabetes prevention", "Blood sugar control", "Insulin resistance",
            "Pre diabetes", "Diabetes complications", "Diabetes medication", "Diabetes care",
            "Managing diabetes", "Diabetes information", "What causes diabetes", "Diabetes risk factors"
        ],
        "hypertension": [
            "High blood pressure", "Hypertension advice", "Lower BP naturally", "BP symptoms",
            "Elevated blood pressure", "High BP", "Hypertension symptoms", "Blood pressure high",
            "Hypertension treatment", "Lower blood pressure", "BP management", "Hypertension causes",
            "Hypertension diet", "Hypertension medication", "Hypertension prevention", "BP control",
            "Hypertension information", "What is hypertension", "Hypertension risk factors"
        ],
        "asthma": [
            "I have asthma", "Asthma attack", "Trouble breathing", "Wheezing", "Asthma symptoms",
            "Asthma flare up", "Asthma inhaler", "Asthma treatment", "Asthma management",
            "Asthma triggers", "Asthma medication", "Asthma emergency", "Shortness of breath asthma",
            "Asthma attack symptoms", "Asthma relief", "Asthma care", "Asthma information"
        ],
        "covid19": [
            "I have covid", "corona symptoms", "loss of taste", "loss of smell", "high fever and cough",
            "COVID symptoms", "Coronavirus symptoms", "COVID 19", "COVID test", "COVID treatment",
            "COVID recovery", "Long COVID", "COVID exposure", "COVID isolation", "COVID precautions",
            "COVID vaccine", "COVID prevention", "COVID information", "COVID care", "COVID guidelines"
        ],
        "mental_health": [
            "I feel sad", "I am depressed", "I have anxiety", "I feel lonely", "Panic attack",
            "feeling down", "stressed out", "Mental health help", "Feeling overwhelmed", "Emotional support",
            "Mental health resources", "Depression help", "Anxiety help", "Stress management",
            "Mental wellness", "Emotional wellness", "Coping strategies", "Mental health support"
        ]
    }
    
    # Expand existing intents
    for tag, new_patterns in expansions.items():
        if tag in intents_dict:
            existing_patterns = set(intents_dict[tag].get('patterns', []))
            # Add new patterns that don't already exist
            for pattern in new_patterns:
                if pattern not in existing_patterns:
                    intents_dict[tag]['patterns'].append(pattern)
        else:
            # Create new intent if it doesn't exist
            intents_dict[tag] = {
                "tag": tag,
                "patterns": new_patterns,
                "responses": ["I understand you're asking about this. Let me help you."],
                "image": None
            }
    
    # Add many new comprehensive healthcare intents
    new_intents = [
        {
            "tag": "heart_disease",
            "patterns": [
                "Heart disease", "Cardiac symptoms", "Heart problems", "Chest discomfort", "Heart palpitations",
                "Irregular heartbeat", "Heart condition", "Cardiovascular disease", "Heart health",
                "Heart attack risk", "Heart disease prevention", "Heart disease symptoms", "Cardiac health"
            ],
            "responses": [
                "Heart disease is a serious condition. Symptoms include chest pain, shortness of breath, and irregular heartbeat. If you experience severe chest pain, call 911 immediately. Regular exercise, a healthy diet, and avoiding smoking can help prevent heart disease."
            ],
            "image": None
        },
        {
            "tag": "arthritis",
            "patterns": [
                "Arthritis", "Joint pain", "Stiff joints", "Joint inflammation", "Rheumatoid arthritis",
                "Osteoarthritis", "Joint stiffness", "Arthritis symptoms", "Joint swelling", "Arthritis treatment",
                "Arthritis pain", "Arthritis management", "Arthritis relief"
            ],
            "responses": [
                "Arthritis causes joint pain and stiffness. Treatment includes medication, physical therapy, and lifestyle changes. Regular gentle exercise can help maintain joint flexibility. Consult a rheumatologist for proper diagnosis and treatment."
            ],
            "image": None
        },
        {
            "tag": "cholesterol",
            "patterns": [
                "High cholesterol", "Cholesterol levels", "Lower cholesterol", "Cholesterol diet",
                "Cholesterol symptoms", "Cholesterol management", "HDL cholesterol", "LDL cholesterol",
                "Cholesterol test", "Cholesterol treatment", "Cholesterol information"
            ],
            "responses": [
                "High cholesterol increases heart disease risk. A diet low in saturated fats, regular exercise, and medication can help manage cholesterol levels. Regular check-ups and blood tests are important for monitoring."
            ],
            "image": None
        },
        {
            "tag": "pregnancy",
            "patterns": [
                "Pregnancy symptoms", "Morning sickness", "Pregnancy care", "Prenatal care",
                "Pregnancy questions", "Pregnant", "Expecting", "Pregnancy health", "Pregnancy concerns",
                "Pregnancy complications", "Pregnancy diet", "Pregnancy exercise"
            ],
            "responses": [
                "Pregnancy requires regular prenatal care. Eat a balanced diet, take prenatal vitamins, avoid alcohol and smoking, and get regular check-ups. If you experience severe symptoms like bleeding or severe pain, contact your doctor immediately."
            ],
            "image": None
        },
        {
            "tag": "child_health",
            "patterns": [
                "Child health", "Baby health", "Infant care", "Toddler health", "Children's health",
                "Pediatric care", "Child symptoms", "Baby symptoms", "Child development", "Child wellness"
            ],
            "responses": [
                "Children's health requires special attention. Ensure proper nutrition, vaccinations, and regular pediatric check-ups. If your child has a high fever, difficulty breathing, or severe symptoms, seek immediate medical care."
            ],
            "image": None
        },
        {
            "tag": "cancer",
            "patterns": [
                "Cancer symptoms", "Cancer prevention", "Cancer screening", "Cancer treatment",
                "Cancer information", "Cancer risk", "Cancer signs", "Early cancer detection",
                "Cancer awareness", "Cancer care"
            ],
            "responses": [
                "Early detection is crucial for cancer treatment. Regular screenings, healthy lifestyle choices, and awareness of symptoms are important. If you notice unusual changes in your body, consult a healthcare professional. This is not a substitute for professional medical advice."
            ],
            "image": None
        },
        {
            "tag": "thyroid",
            "patterns": [
                "Thyroid problems", "Hypothyroidism", "Hyperthyroidism", "Thyroid symptoms",
                "Thyroid disorder", "Thyroid function", "Thyroid treatment", "Thyroid medication",
                "Thyroid health", "Thyroid issues"
            ],
            "responses": [
                "Thyroid disorders can cause fatigue, weight changes, and mood swings. Blood tests can diagnose thyroid issues. Treatment typically involves medication to regulate thyroid hormone levels. Consult an endocrinologist for proper care."
            ],
            "image": None
        },
        {
            "tag": "kidney_disease",
            "patterns": [
                "Kidney problems", "Kidney disease", "Kidney symptoms", "Kidney health",
                "Kidney function", "Kidney stones", "Kidney infection", "Kidney pain",
                "Kidney treatment", "Kidney care"
            ],
            "responses": [
                "Kidney disease symptoms include fatigue, swelling, and changes in urination. Stay hydrated, maintain a healthy diet, and avoid excessive salt. If you experience severe kidney pain or blood in urine, seek immediate medical attention."
            ],
            "image": None
        },
        {
            "tag": "liver_disease",
            "patterns": [
                "Liver problems", "Liver disease", "Liver symptoms", "Liver health",
                "Liver function", "Liver damage", "Liver treatment", "Liver care",
                "Jaundice", "Liver pain"
            ],
            "responses": [
                "Liver disease symptoms include jaundice, fatigue, and abdominal pain. Avoid excessive alcohol, maintain a healthy weight, and get vaccinated for hepatitis. Regular check-ups and blood tests can monitor liver function."
            ],
            "image": None
        },
        {
            "tag": "osteoporosis",
            "patterns": [
                "Osteoporosis", "Bone density", "Bone health", "Bone loss", "Osteoporosis symptoms",
                "Osteoporosis prevention", "Bone strength", "Osteoporosis treatment", "Bone care"
            ],
            "responses": [
                "Osteoporosis weakens bones. Prevention includes adequate calcium and vitamin D, weight-bearing exercise, and avoiding smoking. Bone density tests can detect osteoporosis early."
            ],
            "image": None
        },
        {
            "tag": "eye_problems",
            "patterns": [
                "Eye problems", "Vision issues", "Blurry vision", "Eye pain", "Eye infection",
                "Dry eyes", "Eye strain", "Vision loss", "Eye health", "Eye care",
                "Red eyes", "Itchy eyes", "Watery eyes", "Eye discharge"
            ],
            "responses": [
                "Eye problems require prompt attention. Rest your eyes, use lubricating drops for dryness, and protect your eyes from UV light. If you experience sudden vision loss, severe pain, or eye injury, seek immediate medical care."
            ],
            "image": None
        },
        {
            "tag": "ear_problems",
            "patterns": [
                "Ear pain", "Ear infection", "Hearing loss", "Earache", "Ear discharge",
                "Tinnitus", "Ringing in ears", "Ear problems", "Ear health", "Ear care"
            ],
            "responses": [
                "Ear problems can affect hearing and balance. Keep ears dry, avoid inserting objects, and protect from loud noises. If you experience severe pain, hearing loss, or discharge, consult a healthcare professional."
            ],
            "image": None
        },
        {
            "tag": "urinary_tract_infection",
            "patterns": [
                "UTI", "Urinary tract infection", "Bladder infection", "UTI symptoms",
                "Burning urination", "Frequent urination", "UTI treatment", "UTI prevention"
            ],
            "responses": [
                "UTI symptoms include burning during urination, frequent urination, and cloudy urine. Drink plenty of water, urinate frequently, and maintain good hygiene. Antibiotics are typically needed for treatment."
            ],
            "image": None
        },
        {
            "tag": "pneumonia",
            "patterns": [
                "Pneumonia", "Pneumonia symptoms", "Lung infection", "Chest infection",
                "Pneumonia treatment", "Pneumonia care", "Respiratory infection"
            ],
            "responses": [
                "Pneumonia is a serious lung infection. Symptoms include cough, fever, and difficulty breathing. Rest, hydration, and antibiotics (if bacterial) are important. Seek medical care, especially if breathing becomes difficult."
            ],
            "image": None
        },
        {
            "tag": "bronchitis",
            "patterns": [
                "Bronchitis", "Bronchitis symptoms", "Chest cough", "Bronchitis treatment",
                "Chronic bronchitis", "Acute bronchitis", "Bronchitis care"
            ],
            "responses": [
                "Bronchitis causes persistent cough and chest discomfort. Rest, hydration, and avoiding irritants help. Most cases are viral and resolve with time. If symptoms persist or worsen, consult a doctor."
            ],
            "image": None
        },
        {
            "tag": "sinusitis",
            "patterns": [
                "Sinus infection", "Sinusitis", "Sinus problems", "Sinus pain", "Sinus pressure",
                "Sinus congestion", "Sinusitis symptoms", "Sinusitis treatment"
            ],
            "responses": [
                "Sinusitis causes facial pain, congestion, and headache. Steam inhalation, nasal irrigation, and decongestants can help. If symptoms persist beyond 10 days, antibiotics may be needed."
            ],
            "image": None
        },
        {
            "tag": "gout",
            "patterns": [
                "Gout", "Gout symptoms", "Gout attack", "Joint inflammation gout",
                "Gout pain", "Gout treatment", "Gout management"
            ],
            "responses": [
                "Gout causes sudden severe joint pain, often in the big toe. Avoid purine-rich foods, stay hydrated, and limit alcohol. Medications can help manage acute attacks and prevent recurrence."
            ],
            "image": None
        },
        {
            "tag": "eczema",
            "patterns": [
                "Eczema", "Atopic dermatitis", "Eczema symptoms", "Eczema treatment",
                "Dry itchy skin", "Eczema flare", "Eczema care", "Eczema management"
            ],
            "responses": [
                "Eczema causes dry, itchy, inflamed skin. Keep skin moisturized, avoid triggers, use gentle soaps, and apply prescribed creams. Avoid scratching to prevent infection."
            ],
            "image": None
        },
        {
            "tag": "psoriasis",
            "patterns": [
                "Psoriasis", "Psoriasis symptoms", "Psoriasis treatment", "Scaly skin",
                "Psoriasis flare", "Psoriasis care", "Psoriasis management"
            ],
            "responses": [
                "Psoriasis causes red, scaly patches on skin. Treatment includes topical creams, light therapy, and medications. Stress management and avoiding triggers can help reduce flares."
            ],
            "image": None
        },
        {
            "tag": "obesity",
            "patterns": [
                "Obesity", "Weight management", "Lose weight", "Obesity treatment",
                "Weight loss help", "Obesity prevention", "Healthy weight", "Weight control"
            ],
            "responses": [
                "Obesity management involves a balanced diet, regular exercise, and lifestyle changes. Consult a healthcare provider for a personalized weight management plan. Focus on sustainable changes rather than quick fixes."
            ],
            "image": None
        },
        {
            "tag": "vitamin_deficiency",
            "patterns": [
                "Vitamin deficiency", "Vitamin D deficiency", "Iron deficiency", "B12 deficiency",
                "Vitamin supplements", "Nutrient deficiency", "Vitamin levels", "Deficiency symptoms"
            ],
            "responses": [
                "Vitamin deficiencies can cause various symptoms. A balanced diet is key. Blood tests can identify deficiencies. Supplements may be needed, but consult a healthcare provider for proper dosage."
            ],
            "image": None
        },
        {
            "tag": "sleep_apnea",
            "patterns": [
                "Sleep apnea", "Sleep apnea symptoms", "Snoring", "Sleep apnea treatment",
                "Sleep breathing problems", "CPAP", "Sleep apnea care"
            ],
            "responses": [
                "Sleep apnea causes interrupted breathing during sleep. Symptoms include loud snoring, daytime fatigue, and gasping during sleep. Treatment may include CPAP therapy, lifestyle changes, or surgery. Consult a sleep specialist."
            ],
            "image": None
        },
        {
            "tag": "medication_questions",
            "patterns": [
                "Medication questions", "Drug interactions", "Medicine side effects", "Prescription questions",
                "Medication information", "Drug safety", "Medicine dosage", "Medication help"
            ],
            "responses": [
                "Always consult your pharmacist or doctor about medications. Never stop taking prescribed medications without medical advice. Report any side effects to your healthcare provider immediately."
            ],
            "image": None
        },
        {
            "tag": "vaccination",
            "patterns": [
                "Vaccination", "Vaccines", "Immunization", "Vaccine schedule", "Vaccine safety",
                "Vaccine information", "Flu shot", "Vaccination questions", "Vaccine side effects"
            ],
            "responses": [
                "Vaccinations are important for preventing diseases. Follow recommended vaccination schedules. Consult your healthcare provider about which vaccines you need based on your age, health, and travel plans."
            ],
            "image": None
        },
        {
            "tag": "first_aid",
            "patterns": [
                "First aid", "Emergency care", "First aid tips", "Basic first aid",
                "First aid instructions", "How to help", "Emergency response", "First aid help"
            ],
            "responses": [
                "For emergencies, call 911. Basic first aid includes stopping bleeding, treating burns, and CPR knowledge. Consider taking a first aid course for comprehensive training."
            ],
            "image": None
        },
        {
            "tag": "elderly_care",
            "patterns": [
                "Elderly care", "Senior health", "Aging health", "Senior care", "Elderly health",
                "Aging concerns", "Senior wellness", "Elderly medical care"
            ],
            "responses": [
                "Elderly care requires attention to chronic conditions, medication management, and fall prevention. Regular check-ups, balanced nutrition, and staying active are important for healthy aging."
            ],
            "image": None
        },
        {
            "tag": "women_health",
            "patterns": [
                "Women's health", "Gynecological health", "Women's health questions",
                "Reproductive health", "Women's wellness", "Gynecological care", "Women's health concerns"
            ],
            "responses": [
                "Women's health includes regular gynecological exams, breast health, and reproductive care. Maintain regular check-ups and discuss any concerns with your healthcare provider."
            ],
            "image": None
        },
        {
            "tag": "men_health",
            "patterns": [
                "Men's health", "Men's health questions", "Prostate health", "Men's wellness",
                "Men's health concerns", "Men's medical care", "Men's health issues"
            ],
            "responses": [
                "Men's health includes regular check-ups, prostate health, and cardiovascular care. Don't ignore symptoms and maintain regular medical appointments."
            ],
            "image": None
        },
        {
            "tag": "sexual_health",
            "patterns": [
                "Sexual health", "STD", "STI", "Sexually transmitted disease", "Sexual health questions",
                "STD symptoms", "STD testing", "Sexual health care"
            ],
            "responses": [
                "Sexual health is important. Practice safe sex, get regular screenings, and consult healthcare providers for any concerns. Early detection and treatment are crucial."
            ],
            "image": None
        },
        {
            "tag": "substance_abuse",
            "patterns": [
                "Substance abuse", "Addiction help", "Drug abuse", "Alcohol abuse",
                "Addiction treatment", "Substance abuse help", "Recovery help"
            ],
            "responses": [
                "Substance abuse requires professional help. Reach out to addiction specialists, support groups, or helplines. Recovery is possible with proper treatment and support."
            ],
            "image": None
        },
        {
            "tag": "smoking_cessation",
            "patterns": [
                "Quit smoking", "Stop smoking", "Smoking cessation", "Quit tobacco",
                "Smoking help", "Nicotine addiction", "Quit smoking tips"
            ],
            "responses": [
                "Quitting smoking improves health significantly. Consider nicotine replacement therapy, medications, counseling, or support groups. Your healthcare provider can help create a quit plan."
            ],
            "image": None
        },
        {
            "tag": "stress_management",
            "patterns": [
                "Stress management", "Reduce stress", "Stress relief", "Coping with stress",
                "Stress symptoms", "Stress help", "Manage stress", "Stress reduction"
            ],
            "responses": [
                "Stress management includes exercise, relaxation techniques, adequate sleep, and time management. If stress is overwhelming, consider counseling or therapy."
            ],
            "image": None
        },
        {
            "tag": "preventive_care",
            "patterns": [
                "Preventive care", "Health screening", "Preventive health", "Health checkup",
                "Annual exam", "Preventive medicine", "Health prevention", "Wellness exam"
            ],
            "responses": [
                "Preventive care includes regular check-ups, screenings, vaccinations, and healthy lifestyle choices. Early detection of health issues leads to better outcomes."
            ],
            "image": None
        },
        {
            "tag": "alternative_medicine",
            "patterns": [
                "Alternative medicine", "Herbal remedies", "Natural treatments", "Complementary medicine",
                "Holistic health", "Alternative therapies", "Natural remedies"
            ],
            "responses": [
                "Alternative medicine can complement traditional care, but always inform your healthcare provider about any supplements or alternative treatments you're using to avoid interactions."
            ],
            "image": None
        },
        {
            "tag": "health_insurance",
            "patterns": [
                "Health insurance", "Insurance questions", "Medical insurance", "Coverage questions",
                "Insurance help", "Health coverage", "Insurance information"
            ],
            "responses": [
                "Health insurance questions are best answered by your insurance provider or benefits coordinator. Understand your coverage, copays, and network providers."
            ],
            "image": None
        },
        {
            "tag": "general_health_advice",
            "patterns": [
                "Health advice", "General health", "Health information", "Wellness tips",
                "Health tips", "Stay healthy", "Health questions", "General wellness"
            ],
            "responses": [
                "General health tips include: balanced diet, regular exercise, adequate sleep, stress management, regular check-ups, and avoiding harmful habits like smoking. Consult healthcare providers for personalized advice."
            ],
            "image": None
        }
    ]
    
    # Add new intents
    for new_intent in new_intents:
        if new_intent['tag'] not in intents_dict:
            intents_dict[new_intent['tag']] = new_intent
        else:
            # Merge patterns if intent exists
            existing_patterns = set(intents_dict[new_intent['tag']].get('patterns', []))
            for pattern in new_intent['patterns']:
                if pattern not in existing_patterns:
                    intents_dict[new_intent['tag']]['patterns'].append(pattern)
    
    # Convert back to list format
    data['intents'] = list(intents_dict.values())
    
    # Save expanded intents
    with open('data/intents.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"Expanded training data complete!")
    print(f"Total intents: {len(data['intents'])}")
    total_patterns = sum(len(intent.get('patterns', [])) for intent in data['intents'])
    print(f"Total patterns: {total_patterns}")

if __name__ == "__main__":
    expand_intents()

