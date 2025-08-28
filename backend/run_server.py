"""
Simple script to run the FastAPI server locally
"""
import uvicorn
import sys
import os

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

if __name__ == "__main__":
    print("🚀 Starting Mental Health Support Chatbot API...")
    print("📝 API Documentation will be available at: http://localhost:8000/docs")
    print("🔄 Health check available at: http://localhost:8000/health")
    print("💬 Chat endpoint: POST http://localhost:8000/api/v1/chat")
    print("\n⚠️  Note: This is a demonstration. In production, install requirements:")
    print("   pip install -r requirements.txt")
    print("\n🛑 Press Ctrl+C to stop the server\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )