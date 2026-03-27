import sys, os
sys.path.append(os.path.join(os.path.dirname(__file__), "backend"))
from app.services.rag import ingest_text, clear_knowledge

# Clear and re-train with complete, well-structured content
clear_knowledge()

# Services content - complete answer
services_text = """Adsync Marketing provides the following AI-powered services:

1. AI-Powered Optimization - Predictive AI that forecasts trends, automates decisions, and delivers actionable insights
2. AI Marketing Automation - Intelligent automation that streamlines workflows and powers efficient lead nurturing
3. AI Performance Marketing - AI-powered performance marketing that optimizes campaigns in real time
4. AI Web Design - AI-optimized websites built for high performance, security, and scalable growth
5. AI Text Chat Bots - AI text chatbots delivering 24/7 intelligent customer engagement
6. AI Voice Chat Bots - AI voice chatbots enabling human-like conversations and voice automation
7. AI Marketing & Brand Growth - AI-powered digital marketing, branding, and social media automation
8. AI Software & Intelligent Systems - Scalable software, AI chatbots, and intelligent platforms
9. AI Strategy & Business Consulting - AI strategy and transformation that turn insights into business impact
We specialize in AI-driven branding, performance marketing, global relevance solutions with streamlined onboarding, real-time optimization, personalized strategies, and data-driven insights for maximum efficiency and results."""

# Contact content - complete answer
contact_text = """Adsync Marketing is located at:
Address: 579, 32 D cross, 10th Main Rd, Jayanagar, Bengaluru, Karnataka 560011, India
Email: info@adsyncmarketing.com
Phone: +91 93802 22322
Website: https://adsyncmarketing.com
Office Hours: Monday to Friday, 9 AM to 6 PM IST

You can contact us via phone or email to book an appointment or inquire about our services."""

# About content - complete answer
about_text = """Adsync Marketing, founded in 2018, is a global AI solutions partner for intelligent automation and digital innovation. 
We combine artificial intelligence with proven marketing expertise to deliver performance-driven growth. 
Our mission is to transform bold ideas into high-impact, AI-driven solutions through intelligent strategy and data analytics. 
We help brands expand digitally with precision, clarity and lasting impact."""

# Ingest all content
source_id1, chunks1 = ingest_text("Adsync Marketing - Services", services_text)
print(f"Ingested {chunks1} chunks for Services")

source_id2, chunks2 = ingest_text("Adsync Marketing - Contact Information", contact_text)
print(f"Ingested {chunks2} chunks for Contact")

source_id3, chunks3 = ingest_text("Adsync Marketing - About Us", about_text)
print(f"Ingested {chunks3} chunks for About")

print("\n=== TRAINING COMPLETE ===")
print("Bot can now answer:")
print('- "What services do you provide?"')
print('- "What is your address?"')
print('- "How do I contact you?"')
print('- "Tell me about your company"')
