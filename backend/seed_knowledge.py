#!/usr/bin/env python3
"""
Seed the knowledge base with default SLBot information
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.mongo import get_db
from app.services.rag import ingest_text

def seed_default_knowledge():
    """Seed the knowledge base with default SLBot information"""
    print("🌱 Seeding default knowledge base...")
    
    default_knowledge = """
    Question: What is SLBot?
    Answer: SLBot is an AI-powered voice assistant that helps customers with information, bookings, and support services. It uses advanced natural language processing to understand and respond to customer inquiries.

    Question: What services does SLBot provide?
    Answer: SLBot provides customer support, appointment booking, information lookup, order status checking, and general assistance. It can help with product information, service scheduling, and connecting customers to human agents when needed.

    Question: How do I book an appointment?
    Answer: To book an appointment, simply tell SLBot what service you need and your preferred date and time. SLBot will check availability and confirm the booking with you. You can also ask for available time slots.

    Question: What are your business hours?
    Answer: Our standard business hours are Monday through Friday, 9:00 AM to 6:00 PM. We're closed on weekends and major holidays. SLBot can provide specific holiday information upon request.

    Question: How can I track my order?
    Answer: You can track your order by providing your order number to SLBot. The system will check the current status and provide you with delivery estimates, tracking information, and expected delivery dates.

    Question: What payment methods do you accept?
    Answer: We accept all major credit cards, debit cards, PayPal, and digital payment methods like Apple Pay and Google Pay. SLBot can provide detailed payment information for any specific service.

    Question: Can I speak to a human agent?
    Answer: Yes, you can ask SLBot to connect you with a human agent at any time. Simply say "I want to speak to a human" or "connect me to an agent" and SLBot will transfer you to the next available representative.

    Question: What is your return policy?
    Answer: We offer a 30-day return policy for most items. Products must be in original condition with proof of purchase. SLBot can provide specific return instructions based on your product type.

    Question: How do I contact customer support?
    Answer: You can reach customer support by calling our main line, using the live chat on our website, or by asking SLBot to connect you with an agent. Support is available 24/7 for urgent issues.

    Question: What industries do you serve?
    Answer: We serve various industries including retail, healthcare, education, professional services, and technology companies. SLBot can be customized for specific industry needs and terminology.

    Question: Is SLBot available 24/7?
    Answer: Yes, SLBot is available 24 hours a day, 7 days a week for basic inquiries and support. For complex issues, it can connect you to human agents during business hours.

    Question: How secure is my data?
    Answer: Your data is protected with enterprise-grade encryption and security measures. We comply with GDPR and other privacy regulations. SLBot never stores personal payment information and all conversations are encrypted.

    User: Hello
    Bot: Hello! I'm SLBot, your AI assistant. How can I help you today? I can assist with appointments, orders, product information, or connect you with a human agent.

    User: I need help
    Bot: I'm here to help! What specific assistance do you need? I can help with booking appointments, checking order status, finding product information, or answering general questions.

    User: Thank you
    Bot: You're welcome! Is there anything else I can help you with today?

    User: Goodbye
    Bot: Thank you for contacting us! Have a great day, and feel free to reach out anytime you need assistance.
    """
    
    try:
        # Clear existing knowledge
        from app.services.rag import clear_knowledge
        clear_knowledge()
        print("🧹 Cleared existing knowledge")
        
        # Ingest default knowledge
        result = ingest_text("SLBot Default Knowledge", default_knowledge)
        print(f"✅ Knowledge seeded successfully: {result}")
        
        print("🎉 Default knowledge base seeded successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error seeding knowledge: {e}")
        return False

if __name__ == "__main__":
    seed_default_knowledge()
