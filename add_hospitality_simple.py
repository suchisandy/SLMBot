import requests

def add_hospitality_data():
    """Add hospitality data directly to knowledge base"""
    
    hospitality_texts = [
        {
            "source_name": "Hospitality - Appointments",
            "text": "Question: How do I book an appointment? Answer: You can book an appointment by calling us at 555-0123 or by using our online booking system. We're available Monday through Friday from 9 AM to 6 PM. What type of service are you looking for?"
        },
        {
            "source_name": "Hospitality - Services",
            "text": "Question: What services do you offer? Answer: We offer comprehensive digital marketing services including SEO optimization, social media management, content creation, paid advertising campaigns, website development, and brand consulting."
        },
        {
            "source_name": "Hospitality - Hours",
            "text": "Question: What are your business hours? Answer: Our business hours are Monday through Friday, 9:00 AM to 6:00 PM EST. We're also available for emergency consultations on weekends with prior arrangement."
        },
        {
            "source_name": "Hospitality - Pricing",
            "text": "Question: How much do your services cost? Answer: Our pricing varies based on the scope and complexity of your project. We offer flexible packages starting from $500 for basic services up to $5000+ for comprehensive campaigns."
        },
        {
            "source_name": "Hospitality - Consultations",
            "text": "Question: Do you offer consultations? Answer: Yes! We offer a free 30-minute initial consultation to discuss your business goals and how we can help. During this consultation, we'll assess your needs and recommend the best approach."
        }
    ]
    
    print("🏨 Adding Hospitality Training Data...")
    
    try:
        for data in hospitality_texts:
            ingest_response = requests.post('http://localhost:8000/api/knowledge/ingest/text',
                                           headers={'Content-Type': 'application/json'},
                                           json={
                                               'source_name': data['source_name'],
                                               'text': data['text']
                                           }, timeout=10)
            
            if ingest_response.status_code == 200:
                result = ingest_response.json()
                print(f"✅ Added: {data['source_name']} ({result.get('chunks_indexed', 0)} chunks)")
            else:
                print(f"❌ Failed: {data['source_name']} - {ingest_response.text}")
        
        print("\n🎉 Hospitality data added successfully!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    add_hospitality_data()
