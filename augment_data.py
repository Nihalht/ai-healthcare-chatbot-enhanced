"""
Data augmentation script to generate variations of existing patterns
This helps improve model accuracy by creating more training examples
"""
import json
import random

def augment_patterns():
    """Generate variations of existing patterns"""
    
    # Load intents
    with open('data/intents.json', 'r') as f:
        data = json.load(f)
    
    # Common variations and synonyms
    variations = {
        "I have": ["I'm experiencing", "I'm having", "I feel", "I got", "I've got", "I am experiencing", "I am having"],
        "My": ["The", "This", "My"],
        "hurts": ["pain", "hurting", "ache", "aching", "sore", "soreness", "discomfort"],
        "symptoms": ["signs", "indicators", "manifestations"],
        "treatment": ["remedy", "cure", "solution", "help", "care"],
        "what is": ["tell me about", "explain", "information about", "details about"],
        "how to": ["ways to", "methods to", "tips for", "advice on"],
        "help": ["assistance", "support", "aid", "guidance"]
    }
    
    augmented_count = 0
    
    for intent in data['intents']:
        original_patterns = intent['patterns'].copy()
        new_patterns = []
        
        for pattern in original_patterns:
            pattern_lower = pattern.lower()
            
            # Generate variations
            variations_generated = []
            
            # Add question variations
            if not pattern.endswith('?'):
                variations_generated.append(pattern + "?")
                variations_generated.append("What about " + pattern.lower() + "?")
                variations_generated.append("Tell me about " + pattern.lower())
            
            # Add "I need help with" variations
            if not pattern_lower.startswith(("i need", "help", "what", "how", "tell", "explain")):
                variations_generated.append("I need help with " + pattern.lower())
                variations_generated.append("Help me with " + pattern.lower())
            
            # Add "Can you" variations
            if not pattern_lower.startswith(("can you", "could you")):
                variations_generated.append("Can you help with " + pattern.lower() + "?")
                variations_generated.append("Could you tell me about " + pattern.lower() + "?")
            
            # Add common replacements
            for old, new_list in variations.items():
                if old in pattern_lower:
                    for replacement in new_list:
                        new_pattern = pattern_lower.replace(old, replacement)
                        if new_pattern != pattern_lower and new_pattern not in [p.lower() for p in intent['patterns']]:
                            variations_generated.append(new_pattern.capitalize())
            
            # Add to new patterns if not duplicate
            for var in variations_generated:
                if var.lower() not in [p.lower() for p in intent['patterns']]:
                    new_patterns.append(var)
                    augmented_count += 1
        
        # Add new patterns to intent
        intent['patterns'].extend(new_patterns)
    
    # Save augmented data
    with open('data/intents.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    total_patterns = sum(len(intent.get('patterns', [])) for intent in data['intents'])
    print(f"Data augmentation complete!")
    print(f"Added {augmented_count} new pattern variations")
    print(f"Total patterns: {total_patterns}")

if __name__ == "__main__":
    augment_patterns()

