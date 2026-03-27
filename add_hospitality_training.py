import requests
import json

def add_hospitality_data():
    """Add hospitality and appointment booking training data"""
    
    hospitality_data = [
        {
            "source_name": "Hospitality - Appointment Booking",
            "text": """
            Question: How do I book an appointment?
            Answer: You can book an appointment by calling us at 555-0123 or by using our online booking system. We're available Monday through Friday from 9 AM to 6 PM. What type of service are you looking for?
            
            Question: What services do you offer?
            Answer: We offer comprehensive digital marketing services including SEO optimization, social media management, content creation, paid advertising campaigns, website development, and brand consulting. Each service is customized to meet your specific business needs.
            
            Question: What are your business hours?
            Answer: Our business hours are Monday through Friday, 9:00 AM to 6:00 PM EST. We're also available for emergency consultations on weekends with prior arrangement.
            
            Question: How much do your services cost?
            Answer: Our pricing varies based on the scope and complexity of your project. We offer flexible packages starting from $500 for basic services up to $5000+ for comprehensive campaigns. We'd be happy to provide a detailed quote after understanding your specific requirements.
            
            Question: Do you offer consultations?
            Answer: Yes! We offer a free 30-minute initial consultation to discuss your business goals and how we can help. During this consultation, we'll assess your needs and recommend the best approach for your digital marketing strategy.
            
            Question: How quickly can you start a project?
            Answer: We can typically begin new projects within 1-2 weeks of signing the contract. For urgent projects, we offer expedited services with an additional fee. The exact timeline depends on our current workload and your project requirements.
            
            Question: What information do you need to book an appointment?
            Answer: To book an appointment, we'll need your name, company name, phone number, email address, and a brief description of your project or the services you're interested in. This helps us prepare for our consultation and make the most of our time together.
            
            Question: Can I reschedule my appointment?
            Answer: Absolutely! We understand that schedules change. You can reschedule your appointment by calling us at least 24 hours in advance. There's no fee for rescheduling with proper notice.
            
            Question: Do you work with small businesses?
            Answer: Yes, we specialize in working with small to medium-sized businesses. We understand the unique challenges and budget constraints that smaller businesses face, and we tailor our services accordingly.
            
            Question: What makes you different from other agencies?
            Answer: We focus on personalized service and measurable results. Unlike larger agencies, you'll work directly with experienced professionals who understand your business. We provide detailed analytics and regular updates to ensure you're getting the best ROI on your marketing investment.
            """
        },
        {
            "source_name": "Hospitality - Customer Service",
            "text": """
            Question: How do I contact customer support?
            Answer: You can reach our customer support team by calling 555-0123 during business hours, or by emailing support@adsync.com. We typically respond to emails within 24 hours.
            
            Question: What if I'm not satisfied with the service?
            Answer: We strive for 100% customer satisfaction. If you're not satisfied with our service, please let us know right away and we'll work to resolve the issue. We also offer a satisfaction guarantee on most of our services.
            
            Question: Do you provide ongoing support?
            Answer: Yes, we offer ongoing support and maintenance packages to ensure your digital marketing continues to perform optimally. This includes regular updates, performance monitoring, and strategy adjustments as needed.
            
            Question: How long does a typical project take?
            Answer: Project timelines vary: website development typically takes 4-8 weeks, SEO campaigns show results in 3-6 months, and social media management is ongoing. We'll provide a detailed timeline during our initial consultation.
            """
        },
        {
            "source_name": "Hospitality - Social Conversation",
            "text": """
            User: Hi there!
            Bot: Hello! Welcome to Adsync Marketing. I'm here to help you with all your digital marketing needs. How can I assist you today?
            
            User: How are you?
            Bot: I'm doing great, thank you for asking! I'm excited to help you explore our digital marketing services. What brings you to us today?
            
            User: What's the weather like?
            Bot: I'm focused on helping you with your marketing needs! While I don't have weather information, I'd love to discuss how we can help your business shine online. What services are you interested in?
            
            User: Tell me a joke
            Bot: I'd rather focus on helping you achieve your business goals! But I can tell you that our clients often say our marketing results are no joke - we help businesses grow by an average of 40% in the first 6 months. Shall we discuss how we can help your business?
            
            User: Thank you for your help
            Bot: You're very welcome! I'm glad I could assist you today. Remember, we're here to support your digital marketing journey. Feel free to reach out anytime you have questions or need guidance.
            """
        }
    ]
    
    return hospitality_data

def ingest_hospitality_data():
    """Ingest hospitality data into the knowledge base"""
    
    print("🏨 Adding Hospitality Training Data...")
    
    try:
        # Start a call for testing
        start_response = requests.post('http://localhost:8000/api/calls/start', 
                                      headers={'Content-Type': 'application/json'}, 
                                      data='{}', timeout=5)
        
        if start_response.status_code != 200:
            print("❌ Could not start call for testing")
            return False
            
        # Ingest hospitality data
        hospitality_data = add_hospitality_data()
        
        for data in hospitality_data:
            ingest_response = requests.post('http://localhost:8000/api/knowledge/ingest/text',
                                           headers={'Content-Type': 'application/json'},
                                           json={
                                               'source_name': data['source_name'],
                                               'text': data['text']
                                           }, timeout=10)
            
            if ingest_response.status_code == 200:
                result = ingest_response.json()
                print(f"✅ Ingested: {data['source_name']} ({result.get('chunks_indexed', 0)} chunks)")
            else:
                print(f"❌ Failed to ingest: {data['source_name']}")
                print(f"Error: {ingest_response.text}")
        
        print("\n🎉 Hospitality training data added successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error ingesting hospitality data: {e}")
        return False

if __name__ == "__main__":
    ingest_hospitality_data()
