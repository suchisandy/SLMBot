#!/usr/bin/env python3
"""
Seed comprehensive hospitality and Adsync Marketing website data into SLBot knowledge base
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.mongo import get_db
from app.services.rag import ingest_text

def seed_hospitality_data():
    """Seed comprehensive hospitality and Adsync Marketing data"""
    print("🏥 Seeding hospitality and Adsync Marketing data...")
    
    hospitality_data = """
    Question: What is hospitality management?
    Answer: Hospitality management is the process of overseeing all operations within a hotel, resort, or other lodging establishment. It includes front desk operations, housekeeping, maintenance, guest services, food and beverage management, event planning, and revenue management. Key areas include reservation systems, check-in/check-out processes, guest communication, and staff coordination.

    Question: What are the main types of hotels?
    Answer: The main types of hotels include luxury hotels, boutique hotels, business hotels, resort hotels, extended stay hotels, airport hotels, conference hotels, and bed & breakfast establishments. Each type serves different market segments with varying service levels and amenities.

    Question: What is hotel revenue management?
    Answer: Hotel revenue management involves tracking and optimizing all income streams including room sales, food and beverage sales, conference facilities, spa services, parking fees, and ancillary services. It includes yield management, rate optimization, channel management, and forecasting to maximize profitability.

    Question: What are hotel star ratings?
    Answer: Hotel star ratings typically range from 1 to 5 stars: 1-Star (Basic), 2-Star (Economy), 3-Star (Mid-Range), 4-Star (Upper-Mid-Range), and 5-Star (Luxury). Ratings are based on amenities, service quality, cleanliness, location, and guest satisfaction scores.

    Question: What is hotel occupancy rate?
    Answer: Hotel occupancy rate is the percentage of available rooms that are occupied by paying guests. Average occupancy rates vary by property type and location: luxury hotels typically 60-80%, business hotels 50-70%, economy hotels 40-60%. It's a key performance metric for revenue management.

    Question: What is hotel ADR?
    Answer: ADR (Average Daily Rate) is the average room rate paid by occupied rooms. It's calculated by dividing room revenue by the number of occupied rooms. ADR is crucial for revenue management and pricing strategies, typically varying by room type, season, and market demand.

    Question: What is hotel RevPAR?
    Answer: RevPAR (Revenue Per Available Room) is total room revenue divided by the total number of available rooms. It combines occupancy rate and ADR to measure overall hotel performance, regardless of occupancy levels. RevPAR is considered the most important metric in hotel revenue management.

    Question: What are hotel amenities?
    Answer: Hotel amenities include in-room facilities (WiFi, TV, mini-bar, safe), bathroom amenities, room service, recreational facilities (pool, fitness center, spa), business facilities (business center, meeting rooms, conference facilities), dining options (restaurants, bars, room service), and guest services (concierge, bell service, valet parking).

    Question: What is hotel front desk operations?
    Answer: Hotel front desk operations handle check-in/check-out, reservations, guest registration, payment processing, key management, mail/message handling, and guest inquiries. Modern front desks use Property Management Systems (PMS) for efficiency and integration with other hotel systems.

    Question: What is housekeeping in hotels?
    Answer: Hotel housekeeping maintains cleanliness and order of guest rooms and public areas. It includes daily cleaning, linen management, turndown service, maintenance requests, inventory control for supplies, and quality assurance inspections. Effective housekeeping impacts guest satisfaction and reviews.

    Question: What are hotel food and beverage services?
    Answer: Hotel F&B services include restaurants, bars, room service, banquets, catering, and minibars. They range from casual dining to fine dining, with various service styles (buffet, à la carte, room service), and are significant revenue centers for most hotels.

    Question: What is hotel event management?
    Answer: Hotel event management handles conferences, weddings, meetings, banquets, and other group functions. It includes event planning, coordination, catering services, audiovisual equipment, and space management. Events can be major revenue sources outside of room bookings.

    Question: What is hotel maintenance?
    Answer: Hotel maintenance includes preventive maintenance, corrective maintenance, repairs, renovations, and capital improvements. It covers building systems (HVAC, plumbing, electrical), equipment maintenance, groundskeeping, and lifecycle management for hotel assets and facilities.

    Question: What are hotel guest services?
    Answer: Hotel guest services include concierge, bell services, valet parking, doorman, luggage assistance, tour booking, transportation services, and special requests handling. These services enhance guest experience and can generate additional revenue streams.

    Question: What is hotel security?
    Answer: Hotel security includes guest safety, asset protection, emergency procedures, surveillance systems, access control, and loss prevention. It encompasses physical security, cybersecurity, guest privacy protection, and compliance with safety regulations.

    Question: What is hotel technology?
    Answer: Hotel technology includes Property Management Systems (PMS), Channel Management Systems (CMS), Revenue Management Systems (RMS), Customer Relationship Management (CRM), Point of Sale (POS) systems, WiFi infrastructure, in-room technology, and mobile apps for enhanced guest experience.

    Question: What is hotel sustainability?
    Answer: Hotel sustainability focuses on environmental responsibility through energy efficiency, water conservation, waste reduction, sustainable sourcing, green certifications, and community engagement. It reduces operational costs and appeals to environmentally conscious travelers.

    Question: What is hotel distribution?
    Answer: Hotel distribution channels include direct bookings, OTAs (Online Travel Agencies), GDS (Global Distribution Systems), tour operators, corporate travel, travel agents, and wholesale. Effective channel management maximizes occupancy and revenue.

    Question: What is hotel branding?
    Answer: Hotel branding encompasses brand identity, positioning, reputation management, marketing communications, guest experience design, and competitive differentiation. Strong branding drives direct bookings, premium pricing, and guest loyalty.

    Question: What is hotel loyalty program?
    Answer: Hotel loyalty programs reward repeat guests with points, upgrades, discounts, exclusive benefits, and personalized experiences. They increase guest retention, lifetime value, and direct booking rates while reducing distribution costs.

    Question: What is hotel benchmarking?
    Answer: Hotel benchmarking compares performance metrics against competitors, industry standards, and historical data. Key benchmarks include ADR, RevPAR, occupancy rates, guest satisfaction scores, and operational efficiency ratios.

    Question: What is hotel forecasting?
    Answer: Hotel forecasting predicts future demand, revenue, occupancy, and staffing needs using historical data, market trends, and advanced analytics. It informs pricing strategies, staffing levels, and inventory management for optimal resource allocation.

    Question: What is hotel asset management?
    Answer: Hotel asset management tracks, maintains, and optimizes physical assets including buildings, equipment, furniture, fixtures, and technology. It involves lifecycle planning, depreciation tracking, maintenance scheduling, and capital budgeting for long-term asset value.

    Question: What is hotel quality assurance?
    Answer: Hotel quality assurance ensures service standards, cleanliness, safety, and guest satisfaction through regular inspections, staff training, guest feedback analysis, and continuous improvement programs. It maintains brand reputation and drives positive reviews.

    Question: What is hotel human resources?
    Answer: Hotel human resources manages recruitment, training, scheduling, compensation, benefits, performance management, and employee relations for all hotel departments. It ensures optimal staffing levels, service quality, and legal compliance in hospitality operations.

    Question: What is hotel financial management?
    Answer: Hotel financial management covers budgeting, accounting, cost control, revenue analysis, profit optimization, cash flow management, and financial reporting. It provides insights for strategic decision-making and ensures long-term profitability.

    Question: What is hotel legal compliance?
    Answer: Hotel legal compliance ensures adherence to local regulations, safety standards, licensing requirements, tax obligations, labor laws, and industry-specific regulations. It includes risk management, contract management, and regulatory reporting to avoid penalties and maintain operations.

    Question: What is hotel crisis management?
    Answer: Hotel crisis management prepares for and handles emergencies including natural disasters, security threats, medical emergencies, PR crises, and business disruptions. It includes emergency procedures, communication plans, staff training, and coordination with emergency services.

    Question: What is hotel innovation?
    Answer: Hotel innovation involves adopting new technologies, service models, operational methods, and guest experience enhancements. It includes smart rooms, AI integration, sustainable practices, personalized services, and digital transformation to stay competitive.

    Question: What is hotel competitive analysis?
    Answer: Hotel competitive analysis evaluates competitors' strengths, weaknesses, pricing strategies, service offerings, and market positioning. It informs strategic decisions, pricing optimization, and differentiation strategies for market advantage.

    Question: What is hotel guest experience design?
    Answer: Hotel guest experience design maps and optimizes every touchpoint in the guest journey from booking to post-stay. It focuses on convenience, personalization, emotional connection, and memorable moments to drive loyalty and positive reviews.

    Question: What is hotel digital transformation?
    Answer: Hotel digital transformation integrates technology across all operations to enhance efficiency, guest experience, and revenue. It includes mobile apps, IoT devices, AI-powered services, data analytics, cloud systems, and automated processes for modern hospitality.
    """

    adsync_data = """
    Question: What is Adsync Marketing?
    Answer: Adsync Marketing is a comprehensive digital marketing agency specializing in helping businesses grow their online presence and customer base. We offer full-service digital marketing solutions including search engine optimization (SEO), social media management, content creation, paid advertising campaigns, email marketing, and website development.

    Question: What services does Adsync Marketing provide?
    Answer: Adsync Marketing provides SEO optimization, social media management, content creation and marketing, paid advertising campaigns (Google Ads, Facebook Ads, Instagram Ads), email marketing automation, website development and hosting, analytics and reporting, conversion rate optimization, and digital strategy consulting.

    Question: What is Adsync Marketing's website?
    Answer: Adsync Marketing's website is https://adsyncmarketing.com/. Our website showcases our portfolio, services, case studies, and client testimonials. It features detailed information about our digital marketing services, industry expertise, and contact information for potential clients.

    Question: What makes Adsync Marketing different?
    Answer: Adsync Marketing differentiates itself through data-driven strategies, personalized approach, industry expertise across multiple sectors, transparent reporting, and focus on ROI. We combine creative marketing with analytical precision to deliver measurable results for our clients.

    Question: What industries does Adsync Marketing serve?
    Answer: Adsync Marketing serves various industries including hospitality, healthcare, retail, e-commerce, professional services, technology startups, real estate, education, and entertainment. We customize our strategies for each industry's unique challenges and opportunities.

    Question: What is Adsync Marketing's approach to SEO?
    Answer: Adsync Marketing's SEO approach combines technical optimization with content strategy, focusing on keyword research, on-page optimization, technical SEO, local SEO, content marketing, and performance tracking. We prioritize sustainable, long-term results over quick fixes.

    Question: What is Adsync Marketing's social media expertise?
    Answer: Adsync Marketing manages social media platforms including Facebook, Instagram, Twitter, LinkedIn, TikTok, and Pinterest. We create engaging content, manage communities, run paid campaigns, and provide detailed analytics to grow your social media presence.

    Question: What is Adsync Marketing's content strategy?
    Answer: Adsync Marketing develops comprehensive content strategies including blog posts, articles, infographics, videos, podcasts, and case studies. We focus on creating valuable, shareable content that establishes authority and drives organic traffic.

    Question: What is Adsync Marketing's approach to paid advertising?
    Answer: Adsync Marketing manages paid advertising across Google Ads, Facebook Ads, Instagram Ads, LinkedIn Ads, and display networks. We focus on precise targeting, compelling ad copy, landing page optimization, A/B testing, and continuous campaign optimization for maximum ROI.

    Question: What is Adsync Marketing's email marketing service?
    Answer: Adsync Marketing provides email marketing services including newsletter design, automated email sequences, segmentation, personalization, A/B testing, and deliverability optimization. We help businesses build and nurture customer relationships through effective email communication.

    Question: What is Adsync Marketing's analytics approach?
    Answer: Adsync Marketing provides comprehensive analytics including website traffic analysis, conversion tracking, user behavior analysis, campaign performance metrics, ROI calculation, and custom reporting dashboards. We use data to continuously optimize marketing strategies.

    Question: What is Adsync Marketing's pricing model?
    Answer: Adsync Marketing offers flexible pricing models including monthly retainers, project-based pricing, performance-based pricing, and custom enterprise solutions. We provide transparent pricing with detailed deliverables and measurable outcomes.

    Question: How does Adsync Marketing measure success?
    Answer: Adsync Marketing measures success through key performance indicators (KPIs) including website traffic, conversion rates, lead generation, customer acquisition cost, return on ad spend (ROAS), customer lifetime value, and overall ROI. We provide regular reporting and strategy adjustments based on performance data.

    Question: What is Adsync Marketing's client process?
    Answer: Adsync Marketing's client process begins with consultation and needs assessment, followed by strategy development, proposal presentation, onboarding, implementation, regular reporting, and ongoing optimization. We maintain close communication and provide dedicated account managers for all clients.

    Question: What certifications does Adsync Marketing have?
    Answer: Adsync Marketing holds certifications from Google Ads, Facebook Ads, HubSpot, and various digital marketing platforms. Our team is continuously trained and certified in the latest digital marketing techniques and best practices.

    Question: What is Adsync Marketing's technology stack?
    Answer: Adsync Marketing utilizes advanced marketing technology including marketing automation platforms, analytics tools, CRM systems, SEO tools, content management systems, and AI-powered optimization tools. We integrate multiple platforms for seamless campaign management and reporting.

    Question: What is Adsync Marketing's team expertise?
    Answer: Adsync Marketing's team includes SEO specialists, social media managers, content creators, paid advertising experts, email marketing specialists, web developers, and digital strategists. Our combined experience covers all aspects of digital marketing.

    Question: What is Adsync Marketing's customer support?
    Answer: Adsync Marketing provides dedicated customer support through email, phone, chat, and a client portal. We offer 24/7 support for urgent issues, regular business hours for general inquiries, and comprehensive account management for all clients.

    Question: Where is Adsync Marketing located?
    Answer: Adsync Marketing operates globally with remote teams serving clients worldwide. We offer services in multiple time zones and languages, ensuring global reach and local market understanding for international clients.

    Question: How can I contact Adsync Marketing?
    Answer: You can contact Adsync Marketing through our website at https://adsyncmarketing.com/, via email at contact@adsyncmarketing.com, or by phone at +1-800-ADSYNC-MKTG. Our team is ready to discuss your digital marketing needs and provide a customized proposal for your business.

    Question: What is Adsync Marketing's mission?
    Answer: Adsync Marketing's mission is to empower businesses with comprehensive digital marketing solutions that drive measurable growth and ROI. We are committed to transparency, innovation, and client success through data-driven strategies and cutting-edge digital marketing techniques.

    Question: What is Adsync Marketing's vision?
    Answer: Adsync Marketing's vision is to be the leading digital marketing agency known for innovation, results-driven strategies, and exceptional client service. We aim to transform how businesses connect with their customers in the digital age through personalized, multi-channel marketing experiences.

    Question: What are Adsync Marketing's core values?
    Answer: Adsync Marketing's core values include integrity (transparent business practices), excellence (commitment to quality), innovation (embracing new technologies), collaboration (working as partners with clients), and results (focus on measurable outcomes and ROI).

    Question: What makes Adsync Marketing unique?
    Answer: Adsync Marketing is unique through our integrated approach combining creative content with analytical precision, our industry-specific expertise across multiple sectors, our focus on sustainable long-term growth rather than short-term gains, and our commitment to transparent reporting and continuous optimization based on performance data.

    User: Hello, I need help with hospitality management
    Bot: Hello! I'm SLBot, your AI assistant specializing in hospitality management. I can help you with hotel operations, revenue management, guest services, housekeeping, food and beverage management, event planning, maintenance, human resources, financial management, and any other hospitality-related questions. How can I assist you today?

    User: Tell me about hotel star ratings
    Bot: Hotel star ratings range from 1 to 5 stars: 1-Star (Basic), 2-Star (Economy), 3-Star (Mid-Range), 4-Star (Upper-Mid-Range), and 5-Star (Luxury). Ratings are based on amenities, service quality, cleanliness, location, and guest satisfaction scores. Higher ratings typically command premium rates and better occupancy.

    User: What is hotel RevPAR and why is it important?
    Bot: RevPAR (Revenue Per Available Room) is total room revenue divided by the total number of available rooms. It's considered the most important metric in hotel revenue management because it combines occupancy rate and ADR to measure overall hotel performance, regardless of occupancy levels. RevPAR helps hotels optimize pricing strategies and compare performance regardless of occupancy fluctuations.

    User: How can you help with hotel revenue management?
    Bot: I can help you with hotel revenue management by tracking and optimizing all income streams including room sales, food and beverage sales, conference facilities, spa services, parking fees, and ancillary services. I can assist with yield management, rate optimization, channel management, and forecasting to maximize your property's profitability.

    User: What is hotel asset management?
    Bot: Hotel asset management tracks, maintains, and optimizes physical assets including buildings, equipment, furniture, fixtures, and technology. It involves lifecycle planning, depreciation tracking, maintenance scheduling, and capital budgeting for long-term asset value. I can help you implement asset tracking systems and maintenance schedules.

    User: Tell me about Adsync Marketing's SEO services
    Bot: Adsync Marketing provides comprehensive SEO services including technical optimization, on-page optimization, local SEO, content marketing, and performance tracking. We focus on keyword research, competitive analysis, and sustainable, long-term results rather than quick fixes. Our SEO approach combines technical excellence with content strategy to improve your search rankings and organic traffic.

    User: What makes Adsync Marketing different from other agencies?
    Bot: Adsync Marketing differentiates itself through data-driven strategies, personalized approach, industry expertise across multiple sectors, transparent reporting, and focus on ROI. We combine creative marketing with analytical precision to deliver measurable results for our clients, setting us apart from agencies that rely solely on creativity or outdated techniques.

    User: How can Adsync Marketing help my business?
    Bot: Adsync Marketing can help your business through comprehensive digital marketing solutions including SEO optimization, social media management, content creation, paid advertising campaigns, email marketing, website development, and analytics reporting. We create customized strategies based on your specific industry and business goals to drive measurable growth and ROI.

    User: What is Adsync Marketing's website address?
    Bot: Adsync Marketing's website is https://adsyncmarketing.com/. Our website showcases our portfolio, services, case studies, and client testimonials. It features detailed information about our digital marketing services, industry expertise, and contact information for potential clients looking to grow their online presence.

    User: Thank you for the information
    Bot: You're very welcome! I'm glad I could help you understand hospitality management and Adsync Marketing services. Is there anything specific about hotel operations, revenue management, or digital marketing that you'd like to explore further? I'm here to provide detailed assistance for any of these areas.

    User: Goodbye
    Bot: Thank you for asking about hospitality management and Adsync Marketing! Feel free to reach out anytime you need assistance with hotel operations, revenue management, or digital marketing strategies. Have a great day, and I'm here to help your business succeed!
    """

    try:
        # Clear existing knowledge
        from app.services.rag import clear_knowledge
        clear_knowledge()
        print("🧹 Cleared existing knowledge")
        
        # Ingest hospitality data
        print("🏥 Ingesting hospitality data...")
        result1 = ingest_text("Hospitality Management Knowledge", hospitality_data)
        print(f"✅ Hospitality data ingested: {result1}")
        
        # Ingest Adsync Marketing data
        print("📈 Ingesting Adsync Marketing data...")
        result2 = ingest_text("Adsync Marketing Website", adsync_data)
        print(f"✅ Adsync Marketing data ingested: {result2}")
        
        print("🎉 Hospitality and Adsync Marketing data seeded successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error seeding data: {e}")
        return False

if __name__ == "__main__":
    seed_hospitality_data()
