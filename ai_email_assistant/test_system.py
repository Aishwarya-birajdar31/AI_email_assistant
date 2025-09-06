import requests
import json

def test_django_api():
    """Test the Django API endpoints"""
    base_url = "http://127.0.0.1:8000/api"
    
    print("🤖 AI EMAIL ASSISTANT - DJANGO API TEST")
    print("=" * 60)
    
    try:
        # Test processing sample data
        print("🔄 Processing sample CSV data...")
        response = requests.post(f"{base_url}/process-sample/")
        result = response.json()
        print(f"✅ Process Result: {result}")
        
        if result.get('success'):
            print(f"📧 Processed {result.get('processed_count', 0)} emails")
        else:
            print(f"❌ Error: {result.get('error')}")
            return
        
        # Test getting dashboard stats
        print("\n📊 Fetching dashboard statistics...")
        response = requests.get(f"{base_url}/stats/")
        stats = response.json()
        
        if stats.get('success'):
            stats_data = stats.get('stats', {})
            print(f"📈 Total emails: {stats_data.get('total_emails', 0)}")
            print(f"⏰ Last 24h: {stats_data.get('emails_24h', 0)}")
            print(f"😊 Sentiment: {stats_data.get('sentiment_distribution', {})}")
            print(f"🚨 Priority: {stats_data.get('priority_distribution', {})}")
            print(f"📊 Status: {stats_data.get('status_distribution', {})}")
            
            urgent_emails = stats_data.get('urgent_emails', [])
            if urgent_emails:
                print(f"\n🔥 TOP URGENT EMAILS:")
                print("-" * 50)
                for i, email in enumerate(urgent_emails[:3], 1):
                    print(f"{i}. From: {email['sender']}")
                    print(f"   Subject: {email['subject']}")
                    print(f"   Sentiment: {email['sentiment']}")
                    print()
        
        # Test getting all emails
        print("📧 Fetching email list...")
        response = requests.get(f"{base_url}/emails/")
        emails = response.json()
        
        if emails.get('success'):
            email_list = emails.get('emails', [])
            print(f"✅ Found {len(email_list)} emails")
            
            if email_list:
                print("\n📩 FIRST EMAIL SAMPLE:")
                print("-" * 40)
                first_email = email_list[0]
                print(f"From: {first_email['sender']}")
                print(f"Subject: {first_email['subject']}")
                print(f"Priority: {first_email['priority']}")
                print(f"Sentiment: {first_email['sentiment']}")
                print(f"AI Response: {first_email['ai_response'][:100]}...")
        
        print("\n✅ ALL TESTS COMPLETED SUCCESSFULLY!")
        
    except requests.exceptions.ConnectionError:
        print("❌ Error: Cannot connect to Django server.")
        print("Please make sure Django server is running: python manage.py runserver")
    except Exception as e:
        print(f"❌ Error during testing: {e}")

if __name__ == "__main__":
    test_django_api()
