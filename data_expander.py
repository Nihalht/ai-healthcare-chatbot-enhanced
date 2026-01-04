import json
import os

# Define new comprehensive intents
new_intents = [
    {
        "tag": "asthma",
        "patterns": ["I have asthma", "Asthma attack", "Trouble breathing", "Wheezing"],
        "responses": ["If you are having an asthma attack, use your rescue inhaler immediately. Sit upright. If symptoms don't improve, call emergency services."],
        "image": None
    },
    {
        "tag": "covid19",
        "patterns": ["I have covid", "corona symptoms", "loss of taste", "loss of smell", "high fever and cough"],
        "responses": ["Common COVID-19 symptoms include fever, cough, and loss of taste/smell. Isolate yourself and get tested. Seek medical help if breathing becomes difficult."],
        "image": None
    },
    {
        "tag": "burns",
        "patterns": ["I burned my hand", "Treating a burn", "Skin burn"],
        "responses": ["For minor burns, run cool (not cold) water over the area for 10-15 minutes. Cover with a sterile bandage. Do not pop blisters. Seek help for severe burns."],
        "image": None
    },
    {
        "tag": "cut_wound",
        "patterns": ["I cut myself", "Bleeding form a cut", "How to treat a wound"],
        "responses": ["Apply pressure to stop bleeding. Clean the wound with water. Apply an antibiotic ointment and cover with a bandage. If deep, you may need stitches."],
        "image": None
    },
    {
        "tag": "fracture",
        "patterns": ["I broke my arm", "Bone fracture", "Swollen and painful limb", "Can't move my leg"],
        "responses": ["Immobilize the injured area immediately. Apply ice to reduce swelling. Do not try to realign the bone. Go to the emergency room."],
        "image": None
    },
    {
        "tag": "dehydration",
        "patterns": ["I feel very thirsty", "Dry mouth", "Dark urine", "Dehydration symptoms"],
        "responses": ["Drink small amounts of water or oral rehydration solution frequently. Avoid caffeine and alcohol. If you can't keep fluids down, see a doctor."],
        "image": None
    },
    {
        "tag": "allergy",
        "patterns": ["Allergic reaction", "Sneezing and itching", "Pollen allergy", "Food allergy"],
        "responses": ["Determine the trigger and avoid it. Antihistamines can help with mild symptoms. If you experience difficulty breathing or swelling of the face (anaphylaxis), call 911 immediately."],
        "image": "/static/images/rash_icon.png"
    },
    {
        "tag": "anxiety",
        "patterns": ["I feel anxious", "Heart racing", "Nervousness", "Panic"],
        "responses": ["Try the 5-4-3-2-1 grounding technique. Name 5 things you see, 4 you feel, 3 you hear, 2 you smell, and 1 you taste. Deep breathing helps."],
        "image": None
    },
    {
        "tag": "depression",
        "patterns": ["I feel hopeless", "loss of interest", "feeling empty", "persistent sadness"],
        "responses": ["Depression is a medical condition, not a weakness. Please reach out to a trusted friend or a mental health professional. You matter."],
        "image": None
    },
    {
        "tag": "migraine",
        "patterns": ["Severe headache with nausea", "Sensitivity to light", "Migraine relief", "Aura"],
        "responses": ["Rest in a dark, quiet room. Apply a cool compress to your forehead. Hydrate. Over-the-counter migraine medication might help."],
        "image": None
    },
    {
        "tag": "conjunctivitis",
        "patterns": ["Pink eye", "Red itchy eyes", "Eye discharge", "Conjunctivitis"],
        "responses": ["Pink eye is often contagious. Wash your hands frequently. Apply a warm compress. Consult a doctor for antibiotic eye drops if bacterial."],
         "image": None
    },
    {
        "tag": "sore_throat",
        "patterns": ["My throat hurts", "Pain when swallowing", "Scratchy throat"],
        "responses": ["Gargle with warm salt water. Stay hydrated. Honey and tea can be soothing. OTC lozenges can help numbing the pain."],
        "image": None
    },
    {
        "tag": "toothache",
        "patterns": ["My tooth hurts", "Swollen gum", "Tooth pain"],
        "responses": ["Rinse with warm salt water. Floss gently to remove trapped food. take OTC pain relief. See a dentist as soon as possible."],
        "image": None
    },
    {
        "tag": "sunburn",
        "patterns": ["My skin is red from sun", "Sunburn relief", "Peeling skin"],
        "responses": ["Cool the skin with water. Apply aloe vera or moisturizing lotion. Drink water. Avoid further sun exposure."],
        "image": "/static/images/rash_icon.png"
    },
     {
        "tag": "acne",
        "patterns": ["I have pimples", "Acne treatment", "Bad skin"],
        "responses": ["Keep your face clean. Avoid touching your face. Use non-comedogenic products. Over-the-counter benzoyl peroxide or salicylic acid can help."],
        "image": None
    },
    {
        "tag": "back_pain",
        "patterns": ["My back hurts", "Lower back pain", "Strained back"],
        "responses": ["Rest for a short period, but keep moving gently. Apply heat or ice. OTC pain relievers can help. Improve your posture."],
        "image": None
    },
    {
        "tag": "insomnia",
        "patterns": ["I can't sleep", "Trouble falling asleep", "Waking up tired"],
         "responses": ["Establish a regular sleep schedule. Create a relaxing bedtime routine. Limit screen time before bed. Avoid caffeine in the evening."],
        "image": None
    },
     {
        "tag": "diarrhea",
        "patterns": ["Running stomach", "Diarrhea", "Loose motion"],
        "responses": ["Stay hydrated with water or electrolyte drinks. Avoid dairy and fatty foods. The BRAT diet (Bananas, Rice, Applesauce, Toast) can help."],
        "image": None
    },
    {
        "tag": "vomiting",
        "patterns": ["I am throwing up", "Nausea and vomiting", "Puking"],
        "responses": ["Sip small amounts of clear fluids. Rest sitting up. Avoid solid foods until vomiting stops. Seek help if it persists for >24 hours."],
        "image": None
    },
     {
        "tag": "sprain",
        "patterns": ["Twisted ankle", "Sprained wrist", "Swollen joint"],
        "responses": ["Follow R.I.C.E: Rest, Ice, Compression, Elevation. See a doctor if you can't put weight on it."],
        "image": None
    }
]

# Load existing intents
try:
    with open('data/intents.json', 'r') as f:
        data = json.load(f)
except FileNotFoundError:
    data = {"intents": []}

# Simple merge (avoiding duplicates based on tag)
existing_tags = {i['tag'] for i in data['intents']}
for new_intent in new_intents:
    if new_intent['tag'] not in existing_tags:
        data['intents'].append(new_intent)
        print(f"Added intent: {new_intent['tag']}")
    else:
        # Update existing intent with more patterns if needed?
        # For now, we skip to preserve manual edits or we could merge patterns.
        print(f"Skipping duplicate tag: {new_intent['tag']}")

# Save
with open('data/intents.json', 'w') as f:
    json.dump(data, f, indent=2)

print("Intents expansion complete.")
