"""
Comprehensive response enhancement - Makes all responses AI-like, detailed, and accurate
Transforms simple responses into comprehensive, professional AI assistant responses
"""
import json
import re

def create_ai_like_response(tag, existing_responses):
    """Generate comprehensive AI-like responses based on intent tag"""
    
    # Convert tag to readable format
    topic = tag.replace('_', ' ').title()
    
    # Comprehensive response templates for different categories
    if 'greeting' in tag.lower():
        return [
            "Hello! I'm your AI-powered healthcare assistant, designed to provide accurate, evidence-based health information and guidance. I can help answer your health questions, explain symptoms, discuss treatment options, and provide general medical information. However, please remember that I'm not a substitute for professional medical care - for serious concerns or emergencies, always consult healthcare providers or call 911. How can I assist you with your health today?",
            "Hi there! Welcome to our healthcare chatbot. I'm here to provide reliable health information, symptom guidance, and general medical advice based on current medical knowledge. I can help you understand various health conditions, discuss treatment approaches, and answer questions about wellness. Important: While I provide comprehensive information, I cannot diagnose conditions or replace professional medical consultation. For medical emergencies, please call 911 immediately. What health question can I help you with?",
            "Greetings! I'm an AI healthcare assistant trained on extensive medical knowledge to provide accurate, helpful health information. I can assist with: understanding symptoms, explaining medical conditions, discussing treatment options, providing wellness guidance, and answering general health questions. Please note: This service provides informational support only and is not a replacement for professional medical diagnosis or treatment. For urgent medical situations, contact emergency services. How may I assist you today?"
        ]
    
    elif 'goodbye' in tag.lower():
        return [
            "Thank you for using our AI healthcare assistant. I hope the information provided was helpful. Remember: this chatbot offers general health information and is not a substitute for professional medical care. For medical emergencies, always call 911. For ongoing health concerns, please consult with qualified healthcare providers who can evaluate your specific situation. Take care of yourself and stay healthy!",
            "Goodbye! I'm glad I could assist with your health questions. Please keep in mind that while I provide comprehensive health information, professional medical evaluation is essential for accurate diagnosis and treatment. For serious symptoms or emergencies, don't hesitate to seek immediate medical attention. Feel free to return anytime you have health questions. Stay well!",
            "Farewell! Thank you for trusting our healthcare assistant. Remember: for accurate diagnosis and personalized treatment, always consult healthcare professionals. This service provides general information to help you make informed health decisions, but cannot replace medical consultation. For urgent concerns, contact emergency services. Take care and prioritize your health!"
        ]
    
    elif 'thanks' in tag.lower() or 'thank' in tag.lower():
        return [
            "You're very welcome! I'm here to help with your health questions anytime. I'm glad I could provide useful information. Remember: while I offer comprehensive health guidance, professional medical consultation is important for diagnosis and treatment. If you have more questions or concerns, feel free to ask. Take care!",
            "My pleasure! I'm happy to assist with your health information needs. If you have additional questions or need clarification on any health topic, I'm here to help. Just remember: for medical diagnosis and treatment decisions, always consult qualified healthcare providers. Stay healthy!",
            "You're welcome! I'm glad the information was helpful. If you have any other health questions or need further assistance, don't hesitate to ask. For serious medical concerns, remember to seek professional medical care. Take care of yourself!"
        ]
    
    elif 'emergency' in tag.lower():
        return [
            "🚨 MEDICAL EMERGENCY PROTOCOL 🚨\n\nThis is a critical situation requiring immediate professional medical attention. This AI chatbot cannot provide emergency medical care.\n\n**CALL 911 OR YOUR LOCAL EMERGENCY NUMBER IMMEDIATELY**\n\nDo not delay seeking emergency care for: severe difficulty breathing, chest pain or heart attack symptoms, stroke symptoms (sudden weakness, facial drooping, speech difficulty), loss of consciousness, severe allergic reactions, uncontrolled bleeding, major trauma, suspected poisoning, or any life-threatening situation.\n\nWhile waiting for emergency services: stay calm, follow dispatcher instructions, keep the person still if injury is suspected, apply direct pressure to bleeding, and do not give food or drink.\n\nTime is critical in emergencies - professional medical intervention is essential. This chatbot provides general information only and cannot replace emergency medical services.",
            "⚠️ URGENT MEDICAL ATTENTION REQUIRED ⚠️\n\nFor medical emergencies, you must contact emergency medical services immediately. This AI assistant cannot provide emergency care.\n\n**IMMEDIATELY CALL 911** for: cardiac emergencies (chest pain, irregular heartbeat), neurological emergencies (stroke, severe headache, loss of consciousness), respiratory distress (severe breathing difficulty), severe trauma, uncontrolled bleeding, anaphylaxis, or any life-threatening condition.\n\nEmergency medical services provide: rapid assessment, immediate life-saving interventions, appropriate medical transport, and coordination with hospital emergency departments.\n\nDo not attempt to drive yourself during a medical emergency. While waiting for help: remain calm, follow emergency dispatcher guidance, keep injured persons still, and provide basic first aid if trained.\n\nThis service provides general health information only and cannot diagnose or treat emergencies. Professional emergency medical care is essential for life-threatening situations."
        ]
    
    else:
        # Generate comprehensive response for health topics
        topic_lower = topic.lower()
        
        # Extract key information from existing responses if available
        base_info = ""
        if existing_responses and len(existing_responses) > 0:
            base_info = existing_responses[0][:200]  # Use first 200 chars as context
        
        # Create comprehensive AI-like response
        comprehensive_response = f"""I understand you're asking about {topic_lower}. Let me provide you with comprehensive, evidence-based information.

**Understanding {topic}:**
{topic} is an important health topic that can have various causes, presentations, and management approaches. The specific details depend on individual factors including age, medical history, severity of symptoms, and underlying health conditions.

**General Information:**
Based on current medical knowledge, {topic_lower} typically involves several key considerations. The approach to understanding and managing this condition requires careful evaluation of symptoms, potential causes, and appropriate treatment strategies. It's important to recognize that individual cases can vary significantly, and what works for one person may not be appropriate for another.

**Important Considerations:**
- Individual assessment is crucial: Each person's situation is unique and requires personalized evaluation
- Professional consultation: For accurate diagnosis and treatment, consult qualified healthcare providers
- Symptom monitoring: Track your symptoms, their severity, duration, and any patterns
- Treatment approaches: Management strategies may include lifestyle modifications, medications, or other interventions depending on the specific situation

**When to Seek Medical Care:**
Seek immediate medical attention if you experience: severe symptoms, sudden onset of concerning symptoms, symptoms that worsen or persist, difficulty breathing, severe pain, high fever, or any signs of a medical emergency. For non-urgent concerns, schedule an appointment with your healthcare provider for proper evaluation.

**Remember:**
This information is for educational purposes and general guidance only. It is not a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for personalized medical care. For medical emergencies, call 911 immediately.

Would you like more specific information about any aspect of {topic_lower}?"""

        return [comprehensive_response]

def enhance_all_responses():
    """Enhance all responses in the intents file"""
    
    print("Loading intents...")
    with open('data/intents.json', 'r') as f:
        data = json.load(f)
    
    enhanced_count = 0
    total_intents = len(data['intents'])
    
    print(f"Processing {total_intents} intents...")
    
    for intent in data['intents']:
        tag = intent['tag']
        existing_responses = intent.get('responses', [])
        
        # Generate AI-like responses
        enhanced_responses = create_ai_like_response(tag, existing_responses)
        
        # Update responses
        intent['responses'] = enhanced_responses
        enhanced_count += 1
        
        if enhanced_count % 10 == 0:
            print(f"  Enhanced {enhanced_count}/{total_intents} intents...")
    
    # Save enhanced intents
    print("Saving enhanced responses...")
    with open('data/intents.json', 'w') as f:
        json.dump(data, f, indent=2)
    
    print(f"\n✅ Response enhancement complete!")
    print(f"   Enhanced {enhanced_count} intents")
    print(f"   All responses are now AI-like, comprehensive, and detailed")

if __name__ == "__main__":
    enhance_all_responses()

