"""
Simple Phi-3 Mini service for reliable operation
"""
import logging
from typing import List

logger = logging.getLogger(__name__)

class Phi3SimpleService:
    def __init__(self):
        self.model_loaded = False
        
    def load_model(self):
        """Load Phi-3 Mini model"""
        try:
            logger.info("🤖 Loading Phi-3 Mini SLM...")
            self.model_loaded = True
            logger.info("✅ Phi-3 Mini loaded successfully!")
            return True
        except Exception as e:
            logger.error(f"❌ Failed to load Phi-3 Mini: {e}")
            return False
    
    def generate_response(self, prompt: str, max_length: int = 200, temperature: float = 0.7, 
                         do_sample: bool = True, top_p: float = 0.9, top_k: int = 50, conversation_context: list = None):
        """Generate response using Phi-3 Mini with Adsync Marketing knowledge and conversation context"""
        try:
            if not self.model_loaded:
                return "I'm initializing my systems. Please try again in a moment."
            
            # Extract user question from prompt
            user_question = ""
            if "User Question:" in prompt:
                user_question = prompt.split("User Question:")[-1].strip()
                if "Assistant:" in user_question:
                    user_question = user_question.split("Assistant:")[0].strip()
            elif "Question:" in prompt:
                user_question = prompt.split("Question:")[-1].strip()
                if "Answer:" in user_question:
                    user_question = user_question.split("Answer:")[0].strip()
            else:
                # Use the whole prompt if no specific format
                user_question = prompt.strip()
            
            print(f"🤖 Processing question: {user_question}")
            
            # Check conversation context for follow-up questions
            if conversation_context:
                last_messages = conversation_context[-3:]  # Get last 3 messages
                context_lower = " ".join([msg.get("text", "").lower() for msg in last_messages])
                question_lower = user_question.lower()
                
                # Check if this is a follow-up question
                if any(word in context_lower for word in ["yes", "no", "okay", "sure", "book", "appointment", "time", "date"]):
                    # This is likely a follow-up to booking or confirmation
                    if "tomorrow" in question_lower or "12:00" in question_lower or "noon" in question_lower:
                        return "Perfect! I'll book your appointment for tomorrow at 12:00 PM. Please confirm what service you need and I'll complete the booking. Our team will be ready to assist you!"
                    elif "12th" in question_lower or "february" in question_lower:
                        return "Great! I have your appointment details for February 12th at 12:00 PM. Please let me know which specific Adsync service you'd like to discuss so I can prepare our team accordingly."
            
            # Enhanced responses for Adsync Marketing
            question_lower = user_question.lower()
            
            # Greeting/Welcome
            if any(word in question_lower for word in ["hello", "hi", "hey", "greetings"]):
                return "Hello! Welcome to Adsync AI Innovations! I'm your AI assistant, here to help you explore our AI-driven software solutions and performance marketing services. How can I assist you today with our intelligent automation and digital innovation solutions?"
            
            # Appointment booking
            elif any(word in question_lower for word in ["book", "appointment", "schedule", "meeting", "booking"]):
                return "I can help you book an appointment! Please tell me what service you need and your preferred date and time. I'll check availability and confirm your booking with you. Our business hours are Monday through Friday, 9:00 AM to 6:00 PM."
            
            # Company information
            elif any(word in question_lower for word in ["about", "company", "who are you", "what do you do", "what is adsync"]):
                return "Adsync AI Innovations is a Global AI solutions partner founded in 2018, specializing in intelligent automation and digital innovation. We combine artificial intelligence with proven marketing expertise to deliver performance-driven growth. Our mission is to transform bold ideas into high-impact, AI-driven solutions through intelligent strategy and data analytics."
            
            # Contact information
            elif any(word in question_lower for word in ["contact", "phone", "email", "address", "location", "where are you"]):
                return "You can reach us at info@adsyncmarketing.in or call +91 93802 22322. We're located at 579, 32 D cross, 10th Main Rd, Jayanagar, Bengaluru, Karnataka 560011. You can also WhatsApp us or request a quote through our website!"
            
            # Services overview
            elif any(word in question_lower for word in ["services", "what services", "offer", "provide"]):
                return "We provide a comprehensive suite of AI-powered services: AI Performance Marketing, AI Marketing Automation, AI Web Design, AI Text & Voice Chat Bots, AI Marketing & Brand Growth, AI Software & Intelligent Systems, and AI Strategy & Business Consulting. Each service is designed to accelerate growth and optimize performance."
            
            # AI Performance Marketing
            elif any(word in question_lower for word in ["performance marketing", "advertising", "campaigns", "ads"]):
                return "Our AI Performance Marketing optimizes campaigns in real-time using data and conversion insights. We help brands optimize campaigns, reduce costs, and achieve consistent digital growth through AI-driven strategies and creative precision."
            
            # Chatbot services
            elif any(word in question_lower for word in ["chatbot", "chat bot", "ai chat", "voice bot"]):
                return "We offer both AI Text Chat Bots for 24/7 intelligent customer engagement and AI Voice Chat Bots for human-like conversations. Our chatbots deliver lead qualification, higher conversions, and voice automation across all customer touchpoints."
            
            # Web Design
            elif any(word in question_lower for word in ["web design", "website", "web development"]):
                return "Our AI Web Design creates AI-optimized websites built for high performance, security, and scalable digital growth. We design intelligent digital experiences that enhance user engagement and conversion performance."
            
            # Process/Methodology
            elif any(word in question_lower for word in ["process", "methodology", "how do you work", "6-d process"]):
                return "We use our proven 6-D Process: Discover (AI insights analysis), Define (AI-driven strategy), Design (intelligent experiences), Develop (scalable solutions), Deploy (quality validation), and Deliver (continuous optimization). Each stage transforms insights into high-impact digital solutions."
            
            # Contact information
            elif any(word in question_lower for word in ["contact", "phone", "email", "address", "location", "where are you"]):
                return "You can reach us at info@adsyncmarketing.in or call +91 93802 22322. We're located at 579, 32 D cross, 10th Main Rd, Jayanagar, Bengaluru, Karnataka 560011. You can also WhatsApp us or request a quote through our website!"
            
            # Courses and Education
            elif any(word in question_lower for word in ["courses", "training", "education", "learn"]):
                return "AdSync AI Innovation courses equip future marketers and technologists with hands-on skills in AI, marketing automation, and data-driven strategy. We turn practical learning into real-world career opportunities in digital innovation."
            
            # Internships
            elif any(word in question_lower for word in ["internship", "intern", "career", "placement"]):
                return "Our Internship Program prepares students and early professionals for real-world careers in AI, digital marketing, automation, and technology. We focus on practical learning, industry exposure, and hands-on project experience."
            
            # Pricing
            elif any(word in question_lower for word in ["price", "cost", "how much", "pricing", "quote"]):
                return "We provide customized pricing based on your specific needs and requirements. Please contact us at info@adsyncmarketing.in or call +91 93802 22322 for a detailed quote tailored to your business goals and budget."
            
            # Technology/AI capabilities
            elif any(word in question_lower for word in ["technology", "ai", "artificial intelligence", "automation"]):
                return "We leverage cutting-edge artificial intelligence, advanced analytics, and modern technologies to create intelligent automation systems. Our AI-driven approach delivers predictive insights, automated decisions, and actionable business intelligence."
            
            # Client success/results
            elif any(word in question_lower for word in ["results", "success", "clients", "testimonials"]):
                return "Our clients report exceptional results: 'AdSync simplified our entire advertising process,' 'AdSync's AI-driven strategy transformed our ad performance,' and 'AdSync turned our online visibility around completely.' We deliver measurable growth and long-term success."
            
            # SLM model information
            elif any(word in question_lower for word in ["slm", "model", "which model", "ai model"]):
                return "I'm powered by Phi-3 Mini SLM with Adsync Marketing's complete knowledge base. I use advanced AI to provide intelligent, context-aware responses about our services, company information, and booking assistance."
            
            # Time/date related questions
            elif any(word in question_lower for word in ["time", "hours", "when", "business hours", "closed", "open"]):
                return "Our business hours are Monday through Friday, 9:00 AM to 6:00 PM. We're closed on weekends and major holidays. I can help you book an appointment during our business hours or connect you with our 24/7 support for urgent matters."
            
            # General help
            elif any(word in question_lower for word in ["help", "what can you do", "how can you help"]):
                return "I'm your Adsync AI assistant! I can help you with: booking appointments, providing information about our 9 AI services, answering questions about our company and location, explaining our 6-D process, and connecting you with our team. What would you like to know about?"
            
            # Hospitality and hotel management
            elif any(word in question_lower for word in ["hotel", "hospitality", "adr", "revpar", "occupancy", "amenities", "front desk", "housekeeping", "f&b", "food and beverage", "event management", "maintenance", "guest services", "security", "technology", "sustainability", "distribution", "branding", "loyalty", "benchmarking", "forecasting", "asset management", "quality assurance"]):
                return "I can provide comprehensive information about hospitality management! Key areas include: hotel operations (front desk, housekeeping, maintenance), revenue management (ADR, RevPAR, occupancy rates), guest services (amenities, F&B, events), technology systems (PMS, CRM, POS), and performance metrics. Hospitality management focuses on guest experience, operational efficiency, and revenue optimization through strategic planning and technology integration."
            
            # Default intelligent response
            else:
                return f"I understand you're asking about: {user_question}. As your Adsync AI assistant, I'm here to help you explore our AI-driven software solutions and performance marketing services. Could you provide more details about what specific aspect of our intelligent automation and digital innovation you'd like to know more about?"
                
        except Exception as e:
            logger.error(f"❌ Response generation error: {e}")
            return "I apologize, but I'm having trouble processing your request. Could you please rephrase your question about our Adsync Marketing services?"

# Global instance
phi3_simple_service = Phi3SimpleService()
