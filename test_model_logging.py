"""
Test script to demonstrate model logging
"""
import requests
import json
import time

def test_chat_with_logging():
    """Send test messages to see model actions in terminal"""
    
    url = "http://localhost:8000/api/v1/chat"
    headers = {"Content-Type": "application/json"}
    
    test_messages = [
        "I am feeling very sad today",
        "I am so happy and excited!",
        "I'm really angry about this situation",
        "I'm scared and worried about the future"
    ]
    
    print("🧪 TESTING MODEL LOGGING")
    print("=" * 50)
    print("Check your terminal running the server to see detailed model actions!")
    print("=" * 50)
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n🔄 Test {i}: Sending message: '{message}'")
        
        try:
            response = requests.post(url, headers=headers, json={"message": message})
            if response.status_code == 200:
                data = response.json()
                emotion = data.get('emotion_detected', {})
                print(f"✅ Response received!")
                print(f"   Detected emotion: {emotion.get('emotion', 'unknown')}")
                print(f"   Confidence: {emotion.get('confidence', 0):.1%}")
                print(f"   Response length: {len(data.get('response', ''))} characters")
            else:
                print(f"❌ Error: {response.status_code}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        # Wait a bit between requests to see logs clearly
        time.sleep(2)
    
    print("\n🎉 Testing complete! Check your server terminal for detailed model actions.")

if __name__ == "__main__":
    test_chat_with_logging()