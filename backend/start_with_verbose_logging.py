"""
Start the server with verbose logging to see all model actions
"""
import uvicorn
import sys
import os
import logging

# Add the backend directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure root logger for maximum visibility
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

if __name__ == "__main__":
    print("🚀 Starting Mental Health Support Chatbot API with VERBOSE LOGGING...")
    print("🤖 You will now see detailed model actions in the terminal!")
    print("📝 API Documentation: http://localhost:8000/docs")
    print("🔄 Health check: http://localhost:8000/health")
    print("💬 Chat endpoint: POST http://localhost:8000/api/v1/chat")
    print("🛑 Press Ctrl+C to stop the server")
    print("\n" + "="*80)
    print("MODEL ACTIONS WILL APPEAR BELOW:")
    print("="*80 + "\n")
    
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="debug"
    )