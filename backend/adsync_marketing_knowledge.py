"""
Adsync Marketing Knowledge Base Integration
Complete company information for Phi-3 Mini SLM
"""

ADSYNC_MARKETING_KNOWLEDGE = """
=== COMPANY OVERVIEW ===
Question: What is Adsync Marketing?
Answer: Adsync AI Innovations is a Global AI solutions partner for intelligent automation and digital innovation. Founded in 2018, we help businesses grow through smart technology, strong strategy, and performance-driven marketing. We combine artificial intelligence with proven marketing expertise to deliver performance-driven growth.

Question: When was Adsync Marketing founded?
Answer: Adsync AI Innovations was founded in 2018 and has been helping businesses grow through intelligent technology and data-driven solutions ever since.

Question: What is your mission?
Answer: Our mission is to transform bold ideas into high-impact, AI-driven solutions. Through intelligent strategy and data analytics, we deliver measurable results and scalable business growth.

=== SERVICES ===
Question: What services do you provide?
Answer: We provide a comprehensive suite of AI-powered, digital, and technology-driven services including: AI-Powered Optimization, AI Marketing Automation, AI Performance Marketing, AI Web Design, AI Text Chat Bots, AI Voice Chat Bots, AI Marketing & Brand Growth, AI Software & Intelligent Systems, and AI Strategy & Business Consulting.

Question: What is AI Performance Marketing?
Answer: AI-powered performance marketing that optimizes campaigns in real time using data and conversion insights. We help brands optimize campaigns, reduce costs, and achieve consistent digital growth.

Question: Do you offer chatbot services?
Answer: Yes! We provide both AI Text Chat Bots for 24/7 intelligent customer engagement, lead qualification, and higher conversions, as well as AI Voice Chat Bots enabling human-like conversations and voice automation across customer touchpoints.

Question: What about web design services?
Answer: We offer AI Web Design - AI-optimized websites built for high performance, security, and scalable digital growth. Our designs combine advanced AI insights with proven digital strategies.

Question: Do you provide marketing automation?
Answer: Yes! Our AI Marketing Automation provides intelligent automation that streamlines workflows and powers efficient lead nurturing and campaign execution.

=== PROCESS & METHODOLOGY ===
Question: How do you work with clients?
Answer: We use our proven 6-D Process: Discover (analyze business ecosystem using AI insights), Define (create AI-driven strategy), Design (design intelligent digital experiences), Develop (build scalable solutions), Deploy (deploy with quality validation), and Deliver (continuous optimization and AI-powered insights).

Question: What is your 6-D Process?
Answer: Our 6-D Process combines artificial intelligence, data analytics, and strategic execution: Discover, Define, Design, Develop, Deploy, and Deliver. Each stage transforms insights into scalable, high-impact digital solutions.

=== CONTACT & LOCATION ===
Question: Where are you located?
Answer: We are located at 579, 32 D cross, 10th Main Rd, Jayanagar, Bengaluru, Karnataka 560011, India.

Question: How can I contact you?
Answer: You can reach us at info@adsyncmarketing.in or call +91 93802 22322. You can also WhatsApp us or visit our website to request a quote.

Question: What are your contact details?
Answer: Email: info@adsyncmarketing.in, Phone: +91 93802 22322, Address: 579, 32 D cross, 10th Main Rd, Jayanagar, Bengaluru, Karnataka 560011.

=== EDUCATION & TRAINING ===
Question: Do you offer courses?
Answer: Yes! AdSync AI Innovation courses equip future marketers and technologists with hands-on skills in Artificial Intelligence, marketing automation, and data-driven strategy, turning practical learning into real-world career opportunities.

Question: What about internships?
Answer: We offer an Internship Program designed to prepare students and early professionals for real-world careers in AI, digital marketing, automation, and technology. We focus on practical learning, industry exposure, and hands-on project experience.

=== CLIENT SUCCESS ===
Question: What do your clients say?
Answer: Our clients report great success: "AdSync simplified our entire advertising process," "AdSync's AI-driven strategy transformed our ad performance," and "AdSync turned our online visibility around completely."

Question: Can you share success stories?
Answer: We have numerous success stories that showcase our commitment to performance and growth. Our clients experience simplified advertising processes, transformed ad performance, and completely improved online visibility.

=== PRICING & QUOTES ===
Question: How much do your services cost?
Answer: We provide customized pricing based on your specific needs and requirements. Please contact us for a detailed quote tailored to your business goals and budget.

Question: How can I get a quote?
Answer: You can request a quote by visiting our contact page, calling us at +91 93802 22322, or emailing info@adsyncmarketing.in. We'll provide a detailed quote based on your specific requirements.

=== TECHNICAL CAPABILITIES ===
Question: What technologies do you use?
Answer: We leverage artificial intelligence, advanced analytics, modern technologies, AI models, automation systems, and robust analytics to ensure performance and reliability in all our solutions.

Question: What makes your approach different?
Answer: We combine advanced AI insights with proven digital strategies to drive measurable growth and long-term success. Our AI-driven approach and creative precision help brands optimize campaigns, reduce costs, and achieve consistent digital growth.

=== BUSINESS PHILOSOPHY ===
Question: What is your business philosophy?
Answer: We believe in engineering growth through digital intelligence. From performance marketing to SEO and automation, we design scalable digital solutions that turn data into real business outcomes.

Question: How do you ensure success?
Answer: We deliver continuous value through optimization, AI-powered insights, reporting, and strategic refinement to ensure long-term ROI and business growth. We align strategy, innovation, and performance to create accountable solutions.
"""

def seed_adsync_marketing_knowledge():
    """Seed the knowledge base with Adsync Marketing information"""
    import sys
    import os
    sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    from app.db.mongo import get_db
    from app.services.rag import ingest_text
    
    print("🌱 Seeding Adsync Marketing knowledge base...")
    
    try:
        db = get_db()
        
        # Clear existing Adsync knowledge
        db.knowledge_sources.delete_many({"source": {"$regex": "adsync", "$options": "i"}})
        db.knowledge_chunks.delete_many({"source": {"$regex": "adsync", "$options": "i"}})
        
        # Ingest new knowledge
        source_id, chunk_count = ingest_text("Adsync Marketing Website", ADSYNC_MARKETING_KNOWLEDGE)
        
        print(f"✅ Adsync Marketing knowledge seeded successfully!")
        print(f"📊 Source ID: {source_id}")
        print(f"📝 Chunks created: {chunk_count}")
        
        return source_id, chunk_count
        
    except Exception as e:
        print(f"❌ Failed to seed Adsync Marketing knowledge: {e}")
        return None, 0

if __name__ == "__main__":
    seed_adsync_marketing_knowledge()
