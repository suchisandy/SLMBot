"""
Local Phi-3 service that doesn't require external APIs
"""
from __future__ import annotations
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class Phi3MiniLocal:
    def __init__(self):
        self.model_loaded = False
        
    def load_model(self):
        """Mock Phi-3 Mini for local development"""
        try:
            logger.info("Loading local Phi-3 Mini simulation...")
            self.model_loaded = True
            logger.info("✅ Local Phi-3 Mini loaded successfully!")
            return True
        except Exception as e:
            logger.error(f"Failed to load local model: {e}")
            return False
    
    def generate_response(self, prompt: str, context: List[str] = None) -> str:
        """Generate response using local knowledge and logic"""
        try:
            if not self.model_loaded:
                return "I'm initializing my systems. Please try again in a moment."
            
            # Simple rule-based responses for common questions
            prompt_lower = prompt.lower()
            
            # Greeting responses
            if any(greeting in prompt_lower for greeting in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
                return "Hello! Thank you for calling Adsync Marketing. I'm your AI assistant, specializing in digital marketing solutions. How can I help you today? I can assist with SEO optimization, social media management, content creation, paid advertising campaigns, website development, or analytics reporting."
            
            # Help requests
            elif any(help_word in prompt_lower for help_word in ["help", "what can you do", "assist", "support"]):
                return "I'm here to help! I can assist with booking appointments, checking order status, finding product information, answering general questions, and connecting you with human agents when needed."
            
            # Appointment questions
            elif any(appt_word in prompt_lower for appt_word in ["appointment", "book", "schedule", "meeting"]):
                return "I can help you book an appointment! Please tell me what service you need and your preferred date and time. I'll check availability and confirm the booking with you."
            
            # Order status
            elif any(order_word in prompt_lower for order_word in ["order", "track", "status", "delivery"]):
                return "I can help you track your orders! Please provide your order number and I'll check the current status and delivery information for your Adsync Marketing campaigns."
            
            # Product/Service information
            elif any(product_word in prompt_lower for product_word in ["product", "service", "information", "details"]):
                return "I can provide detailed information about our Adsync Marketing services! Please let me know which specific service you're interested in - SEO optimization, social media management, content creation, or paid advertising campaigns."
            
            # Marketing specific questions
            elif any(marketing_word in prompt_lower for marketing_word in ["marketing", "advertising", "seo", "social media", "campaign", "analytics"]):
                return "I specialize in digital marketing solutions! I can help you with SEO optimization, social media management, content creation, paid advertising campaigns, website analytics, and conversion rate optimization. What specific marketing service would you like to explore?"
            
            # Pricing/Quotes
            elif any(price_word in prompt_lower for price_word in ["price", "cost", "quote", "pricing", "how much"]):
                return "I can provide detailed pricing information for our Adsync Marketing services! Our pricing varies based on your specific needs - whether you're looking for SEO services, social media management, or comprehensive digital marketing packages. Would you like me to connect you with a sales representative for a custom quote?"
            
            # Human agent request
            elif any(human_word in prompt_lower for human_word in ["human", "agent", "representative", "person", "speak to someone"]):
                return "I can connect you with a human agent right away! Let me transfer you to the next available representative who can better assist you."
            
            # Business hours
            elif any(hours_word in prompt_lower for hours_word in ["hours", "time", "when are you open", "business hours"]):
                return "Our standard business hours are Monday through Friday, 9:00 AM to 6:00 PM. We're closed on weekends and major holidays. I can provide specific holiday information if needed."
            
            # Contact information
            elif any(contact_word in prompt_lower for contact_word in ["contact", "phone", "email", "address"]):
                return "You can reach our customer support team by calling our main line, using the live chat on our website, or asking me to connect you with an agent. Support is available 24/7 for urgent issues."
            
            # Payment methods
            elif any(payment_word in prompt_lower for payment_word in ["payment", "pay", "credit card", "methods"]):
                return "We accept all major credit cards, debit cards, PayPal, and digital payment methods like Apple Pay and Google Pay. All transactions are secure and encrypted."
            
            # Return policy
            elif any(return_word in prompt_lower for return_word in ["return", "refund", "policy"]):
                return "We offer a 30-day return policy for most items. Products must be in original condition with proof of purchase. I can provide specific return instructions based on your product type."
            
            # Security/privacy
            elif any(security_word in prompt_lower for security_word in ["security", "privacy", "data", "safe", "encrypted"]):
                return "Your data is protected with enterprise-grade encryption and security measures. We comply with GDPR and other privacy regulations. Your information is always safe with us."
            
            # Industries served
            elif any(industry_word in prompt_lower for industry_word in ["industries", "sectors", "business types"]):
                return "We serve various industries including retail, healthcare, education, professional services, and technology companies. Our system can be customized for specific industry needs and terminology."
            
            # Availability
            elif any(availability_word in prompt_lower for availability_word in ["24/7", "available", "always open", "anytime"]):
                return "I'm available 24 hours a day, 7 days a week for basic inquiries and support. For complex issues, I can connect you to human agents during business hours."
            
            # Thank you
            elif any(thanks_word in prompt_lower for thanks_word in ["thank", "thanks", "appreciate", "goodbye"]):
                return "You're very welcome! Is there anything else I can help you with today?"
            
            # Default response with context consideration
            elif context:
                context_str = " ".join(context[-2:])  # Use last 2 context items
                return f"Based on our conversation about {context_str}, I can help you with that. Could you provide more specific details about what you need?"
            
            # Default fallback
            else:
                return "I'm here to help! While I may not have specific information about that, I can try to assist you or connect you with someone who can help better. What specific aspect would you like to explore?"
                
        except Exception as e:
            logger.error(f"Response generation error: {e}")
            return "I apologize, but I encountered an error. Please try again or let me connect you with a human agent."
    
    def generate_embedding(self, text: str) -> List[float]:
        """Generate simple embeddings for text similarity"""
        try:
            # Simple word-based embedding simulation
            words = text.lower().split()
            # Create a simple 100-dimensional embedding based on word characters
            embedding = []
            for i in range(100):
                if i < len(words):
                    word = words[i % len(words)]
                    # Simple character-based features
                    embedding.extend([
                        ord(word[0]) if word else 0,  # First character
                        len(word) % 10,  # Length mod 10
                        sum(ord(c) for c in word) % 100,  # Character sum mod 100
                        hash(word) % 1000,  # Word hash mod 1000
                    ])
                else:
                    embedding.extend([0, 0, 0, 0])  # Padding for missing words
            
            return embedding[:100]  # Ensure exactly 100 dimensions
            
        except Exception as e:
            logger.error(f"Embedding generation error: {e}")
            return [0.0] * 100  # Return zero embedding on error
