"""
Test the real AI models to show detailed logging
"""
import requests
import json
import time

def test_real_ai_models():
    """Test the real AI models and show logging"""
    
    url = "http://localhost:8000/api/v1/chat"
    headers = {"Content-Type": "application/json"}
    
    test_messages = [
        "I am feeling very sad and lonely today",
        "I'm so happy and excited about my new job!",
        "I'm really angry and frustrated with everything",
        "I'm scared and anxious about the future"
    ]
    
    print("🚀 TESTING REAL AI MODELS")
    print("=" * 60)
    print("🔍 Check your server terminal to see DETAILED MODEL ACTIONS!")
    print("   You should see:")
    print("   🤖 EMOTION MODEL: Using real BERT model")
    print("   🚀 USING REAL AI MODEL: Running BERT emotion classification...")
    print("   📊 REAL AI MODEL: Primary emotion detected with confidence")
    print("   🤖 RESPONSE MODEL: Using real language model")
    print("=" * 60)
    
    for i, message in enumerate(test_messages, 1):
        print(f"\n🧪 Test {i}: '{message}'")
        print("   ⏳ Sending to AI models...")
        
        try:
            response = requests.post(url, headers=headers, json={"message": message})
            if response.status_code == 200:
                data = response.json()
                emotion_data = data.get('emotion_detected', {})
                
                print(f"   ✅ AI Analysis Complete!")
                print(f"   🧠 Emotion: {emotion_data.get('emotion', 'unknown')}")
                print(f"   📊 Confidence: {emotion_data.get('confidence', 0):.1%}")
                print(f"   💬 Response: {len(data.get('response', ''))} characters")
                print(f"   🔍 CHECK TERMINAL for detailed model processing!")
            else:
                print(f"   ❌ Error: {response.status_code}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
        
        # Wait between requests to see logs clearly
        time.sleep(3)
    
    print(f"\n🎉 REAL AI MODEL TESTING COMPLETE!")
    print("=" * 60)
    print("📋 What you should have seen in your server terminal:")
    print("   🤖 Real BERT emotion model loading and processing")
    print("   📊 Actual confidence scores from AI model")
    print("   🚀 Real language model generating responses")
    print("   ✅ Step-by-step AI processing with emojis")
    print("=" * 60)

if __name__ == "__main__":
    test_real_ai_models()